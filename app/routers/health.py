"""Health route.

Story: a caller asks if the API is up.
Steps: return the same status body.
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
