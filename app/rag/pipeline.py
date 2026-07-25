from app.prompts.system_prompt import SYSTEM_PROMPT
from app.rag.retriever import Retriever
from app.services.llm_service import LLMService
from app.services.session_manager import SessionManager
from app.safety.guardrails import SafetyGuard

from app.services.booking_service import BookingService
from app.services.booking_flow import BookingFlow

from app.database.database import SessionLocal
from app.database.models import Appointment


class ChatPipeline:

    def __init__(self):
        self.retriever = Retriever()
        self.session_manager = SessionManager()

    # ----------------------------------------------------
    # Build Knowledge Context
    # ----------------------------------------------------

    def build_context(self, docs):

        context = ""

        for doc in docs:

            context += f"""
SOURCE: {doc.metadata.get("source")}
SECTION: {doc.metadata.get("heading")}

{doc.page_content}

----------------------------
"""

        return context

    # ----------------------------------------------------
    # Main Chat Function
    # ----------------------------------------------------

    def ask(self, session_id: str, question: str):

        # ====================================================
        # STEP 1 : SAFETY CHECK
        # ====================================================

        safety = SafetyGuard.check(question)

        if safety["blocked"]:
            return {
                "answer": safety["answer"],
                "sources": ["Safety Rules"]
            }

        # ====================================================
        # STEP 2 : START BOOKING
        # ====================================================

        if BookingService.is_booking_request(question):

            if not BookingFlow.active(session_id):

                first_question = BookingFlow.start(session_id)

                return {
                    "answer":
                        "I'd be happy to help you schedule an appointment.\n\n"
                        + first_question,
                    "sources": ["Appointment Booking"]
                }

        # ====================================================
        # STEP 3 : CONTINUE BOOKING
        # ====================================================

        if BookingFlow.active(session_id):

            success, response = BookingFlow.save_answer(
                session_id,
                question
            )

            # Validation failed
            if not success:

                return {
                    "answer": response,
                    "sources": ["Appointment Validation"]
                }

            # Ask next question
            if response is not None:

                return {
                    "answer": response,
                    "sources": ["Appointment Booking"]
                }

            # Booking completed

            data = BookingFlow.finish(session_id)

            db = SessionLocal()

            appointment = Appointment(
                full_name=data["full_name"],
                phone=data["phone"],
                preferred_date=data["date"],
                preferred_time=data["time"],
                reason=data["reason"]
            )

            db.add(appointment)
            db.commit()
            db.close()

            return {
                "answer": f"""
✅ Your appointment request has been submitted successfully.

Name: {data["full_name"]}
Phone: {data["phone"]}
Date: {data["date"]}
Time: {data["time"]}
Reason: {data["reason"]}

Our staff will contact you shortly to confirm your appointment.
""",
                "sources": ["Appointment Database"]
            }

        # ====================================================
        # STEP 4 : LOAD CHAT HISTORY
        # ====================================================

        history = self.session_manager.get_history(session_id)

        conversation = ""

        for msg in history:

            conversation += f"""
{msg["role"]}:
{msg["message"]}

"""

        # ====================================================
        # STEP 5 : RETRIEVE KNOWLEDGE
        # ====================================================

        docs = self.retriever.retrieve(question)

        context = self.build_context(docs)

        # ====================================================
        # STEP 6 : BUILD PROMPT
        # ====================================================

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

You are the AI assistant for Rashid Dental Clinic.

Always answer using the Verified Knowledge Base whenever the answer exists.

Use Previous Conversation to resolve references such as:

- he
- she
- him
- her
- it
- there
- they
- them
- his
- her

Combine multiple retrieved documents when needed.

If the answer truly does not exist,
politely state that the information is unavailable.

Never invent clinic information.

Always sound professional and concise.

Mention the source(s) used.

====================================================
CURRENT USER QUESTION
====================================================

{question}
"""

        # ====================================================
        # STEP 7 : GENERATE RESPONSE
        # ====================================================

        answer = LLMService.generate(prompt)

        # ====================================================
        # STEP 8 : SAVE CHAT HISTORY
        # ====================================================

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

        # ====================================================
        # STEP 9 : COLLECT SOURCES
        # ====================================================

        sources = []

        for doc in docs:

            source = doc.metadata.get("source")

            if source and source not in sources:
                sources.append(source)

        return {
            "answer": answer,
            "sources": sources
        }