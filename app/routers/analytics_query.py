"""Map analytics query-string params to AnalyticsQuery.

Story: a caller sends a time range and optional categories.
Steps: read the params, build the query, or return the same 422 detail.
"""

from __future__ import annotations

from datetime import date

from fastapi import HTTPException, Query
from pydantic import ValidationError

from app.analytics_models import AnalyticsQuery, AnalyticsTimeRange, TimeRangePreset
from app.models import Category


def build_analytics_query(
    preset: TimeRangePreset | None = None,
    n_days: int | None = Query(default=None, ge=1),
    start_date: date | None = None,
    end_date: date | None = None,
    categories: list[Category] | None = Query(default=None),
) -> AnalyticsQuery:
    """Map flat query params to the #3 AnalyticsQuery contract."""
    try:
        return AnalyticsQuery(
            time_range=AnalyticsTimeRange(
                preset=preset,
                n_days=n_days,
                start_date=start_date,
                end_date=end_date,
            ),
            categories=categories,
        )
    except ValidationError as exc:
        # Drop raw input/ctx. They may contain date/enum objects that break JSON.
        detail = [
            {"type": err["type"], "loc": list(err.get("loc", ())), "msg": err["msg"]}
            for err in exc.errors()
        ]
        raise HTTPException(status_code=422, detail=detail) from exc
