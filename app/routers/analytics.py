"""Analytics REST endpoints (#6).

Story: a caller asks for spending, a summary, insights, or receipt coverage.
Steps: read the query, load the receipt folder, then return the matching totals.
"""

from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter, Depends

from app.aggregation import aggregate_spending
from app.analytics_models import (
    AggregationResponse,
    AnalyticsQuery,
    ReceiptCoverageResponse,
    SummaryResponse,
)
from app.config import get_receipt_data_path
from app.coverage import receipt_coverage
from app.insight_models import InsightResponse
from app.insight_service import generate_insights
from app.routers.analytics_query import build_analytics_query
from app.summary import build_summary

router = APIRouter(prefix="/analytics", tags=["analytics"])


def get_data_path() -> Path:
    """Resolved receipt directory. Overridden in tests."""
    return get_receipt_data_path()


@router.get("/spending", response_model=AggregationResponse)
def get_spending(
    query: AnalyticsQuery = Depends(build_analytics_query),
    data_path: Path = Depends(get_data_path),
) -> AggregationResponse:
    """Category totals for a time range (after receipt deduplication)."""
    return aggregate_spending(query, data_path=data_path)


@router.get("/summary", response_model=SummaryResponse)
def get_summary(
    query: AnalyticsQuery = Depends(build_analytics_query),
    data_path: Path = Depends(get_data_path),
) -> SummaryResponse:
    """Structured summary facts derived from spending aggregation."""
    aggregation = aggregate_spending(query, data_path=data_path)
    return build_summary(aggregation, time_range=query.time_range)


@router.get("/insights", response_model=InsightResponse)
def get_insights(
    query: AnalyticsQuery = Depends(build_analytics_query),
    data_path: Path = Depends(get_data_path),
) -> InsightResponse:
    """Budget and diet insight signals for a time range (#10)."""
    aggregation = aggregate_spending(query, data_path=data_path)
    summary = build_summary(aggregation, time_range=query.time_range)
    return InsightResponse(
        period_label=summary.period_label,
        total_spend=summary.total_spend,
        insights=generate_insights(summary),
    )


@router.get("/receipts", response_model=ReceiptCoverageResponse)
def get_receipts(
    data_path: Path = Depends(get_data_path),
) -> ReceiptCoverageResponse:
    """Coverage and dedup metadata for debugging duplicate hash files."""
    return receipt_coverage(data_path)
