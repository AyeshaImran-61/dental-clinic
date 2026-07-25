from app.prompts.system_prompt import SYSTEM_PROMPT
from app.rag.retriever import Retriever
from app.services.llm_service import LLMService
from app.services.session_manager import SessionManager
from app.safety.guardrails import SafetyGuard

from app.services.booking_service import BookingService
from app.services.booking_flow import BookingFlow

from app.database.database import SessionLocal
from app.database.models import Appointment

from app.utils.logger import logger


class ChatPipeline:

    def __init__(self):
        self.retriever = Retriever()
        self.session_manager = SessionManager()

    def build_context(self, docs):

        context = ""

        for doc in docs:

            context += f"""
SOURCE: {doc.metadata.get('source')}
SECTION: {doc.metadata.get('heading')}

{doc.page_content}

-----------------------------------------
"""

        return context

    def ask(self, session_id: str, question: str):

        logger.info(f"User [{session_id}] asked: {question}")

        # =====================================================
        # STEP 1 - SAFETY CHECK
        # =====================================================

        safety = SafetyGuard.check(question)

        if safety["blocked"]:
            return {
                "answer": safety["answer"],
                "sources": ["Safety Rules"]
            }

        # =====================================================
        # STEP 2 - START BOOKING FLOW
        # =====================================================

        if BookingService.is_booking_request(question):

            if not BookingFlow.active(session_id):

                first_question = BookingFlow.start(session_id)

                return {
                    "answer": (
                        "I'd be happy to help you book an appointment.\n\n"
                        + first_question
                    ),
                    "sources": ["Appointment Booking"]
                }

        # =====================================================
        # STEP 3 - CONTINUE BOOKING FLOW
        # =====================================================

        if BookingFlow.active(session_id):

            success, next_question = BookingFlow.save_answer(
                session_id,
                question
            )

            if not success:

                return {
                    "answer": next_question,
                    "sources": ["Appointment Validation"]
                }

            if next_question:

                return {
                    "answer": next_question,
                    "sources": ["Appointment Booking"]
                }

            # =====================================================
            # BOOKING COMPLETED
            # =====================================================

            data = BookingFlow.finish(session_id)

            db = SessionLocal()

            try:

                appointment = Appointment(
                    full_name=data["full_name"],
                    phone=data["phone"],
                    preferred_date=data["date"],
                    preferred_time=data["time"],
                    reason=data["reason"]
                )

                db.add(appointment)
                db.commit()
                db.refresh(appointment)

                logger.info(
                    f"New appointment created: "
                    f"ID={appointment.id}, "
                    f"Name={appointment.full_name}"
                )

            finally:

                db.close()

            return {
                "answer": (
                    "✅ Your appointment has been submitted successfully.\n\n"
                    f"Name: {data['full_name']}\n"
                    f"Phone: {data['phone']}\n"
                    f"Date: {data['date']}\n"
                    f"Time: {data['time']}\n"
                    f"Reason: {data['reason']}\n\n"
                    "Our staff will contact you shortly to confirm your appointment."
                ),
                "sources": ["Appointment Database"]
            }

        # =====================================================
        # STEP 4 - LOAD CHAT HISTORY
        # =====================================================

        history = self.session_manager.get_history(session_id)

        conversation = ""

        for msg in history:

            conversation += f"""
{msg['role']}:
{msg['message']}

"""

        # =====================================================
        # STEP 5 - RETRIEVE KNOWLEDGE
        # =====================================================

        docs = self.retriever.retrieve(question)

        context = self.build_context(docs)

        # =====================================================
        # STEP 6 - BUILD PROMPT
        # =====================================================

        prompt = f"""
{SYSTEM_PROMPT}

====================================================
PREVIOUS CONVERSATION
====================================================

{conversation}

====================================================
VERIFIED KNOWLEDGE BASE
====================================================

{context}

====================================================
INSTRUCTIONS
====================================================

IMPORTANT:

The VERIFIED KNOWLEDGE BASE below is the ONLY trusted source.

If the answer exists in the knowledge base, you MUST answer from it.

Never claim information is unavailable when it is present.

Never ignore the retrieved context.

If multiple chunks mention the same topic, combine them into one answer.

Only if the information does not exist in any retrieved chunk may you answer that it is unavailable.

====================================================
CURRENT USER QUESTION
====================================================

{question}
"""

        # =====================================================
        # STEP 7 - GENERATE RESPONSE
        # =====================================================

        answer = LLMService.generate(prompt)

        logger.info(f"Assistant replied: {answer}")

        # =====================================================
        # STEP 8 - SAVE CHAT HISTORY
        # =====================================================

        self.session_manager.add_message(
            session_id=session_id,
            role="User",
            message=question
        )

        self.session_manager.add_message(
            session_id=session_id,
            role="Assistant",
            message=answer
        )

        # =====================================================
        # STEP 9 - COLLECT SOURCES
        # =====================================================

        sources = []

        for doc in docs:

            source = doc.metadata.get("source")

            if source and source not in sources:
                sources.append(source)

        return {
            "answer": answer,
            "sources": sources
        }