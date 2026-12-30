"""Natural-language question answering endpoint (#8).

Story: a caller posts a spending question.
Steps: resolve the receipt folder, require the hosted AI key, then answer.
"""

from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException

from app.config import get_anthropic_api_key, get_data_path
from app.questions.answer import answer_question
from app.questions.client import AnthropicClaudeClient, ClaudeCompleter
from app.questions.models import QuestionRequest, QuestionResponse

router = APIRouter(tags=["questions"])


def get_claude() -> ClaudeCompleter:
    """Live Claude client. Overridden in tests with a stub."""
    if not get_anthropic_api_key():
        raise HTTPException(
            status_code=503,
            detail="ANTHROPIC_API_KEY is not configured (see .env.example)",
        )
    return AnthropicClaudeClient()


@router.post("/questions", response_model=QuestionResponse)
def post_question(
    body: QuestionRequest,
    data_path: Path = Depends(get_data_path),
    claude: ClaudeCompleter = Depends(get_claude),
) -> QuestionResponse:
    """Answer a spending question grounded in analytics facts."""
    return answer_question(
        body.question,
        data_path=data_path,
        claude=claude,
        start_date=body.start_date,
        end_date=body.end_date,
    )
