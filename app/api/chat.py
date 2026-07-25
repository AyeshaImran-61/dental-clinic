from fastapi import APIRouter, HTTPException, Request

from app.schemas.chat import ChatRequest
from app.schemas.response import ChatResponse

from app.rag.pipeline import ChatPipeline

from app.core.rate_limit import limiter


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

pipeline = ChatPipeline()


@router.post("", response_model=ChatResponse)
@limiter.limit("10/minute")
def chat(request: Request, data: ChatRequest):

    try:

        response = pipeline.ask(
            data.session_id,
            data.message
        )

        return ChatResponse(
            answer=response["answer"],
            sources=response["sources"]
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )