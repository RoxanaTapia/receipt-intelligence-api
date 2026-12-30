"""Read the JSON Claude returns when it decides what kind of spending question this is.

Story: a caller asks a spending question in plain language.
Steps: send the routing prompt, parse the JSON, then return the routed query.
"""

from __future__ import annotations

import json
import re
from datetime import date

from app.analytics_models import ReceiptCoverageResponse
from app.questions.client import ClaudeCompleter
from app.questions.models import RoutedQuery
from app.questions.prompts import ROUTING_SYSTEM, build_routing_user_message

_JSON_FENCE = re.compile(r"^```(?:json)?\s*|\s*```$", re.IGNORECASE | re.MULTILINE)


def _route_question(
    question: str,
    claude: ClaudeCompleter,
    *,
    coverage: ReceiptCoverageResponse,
    client_start: date | None = None,
    client_end: date | None = None,
) -> RoutedQuery:
    raw = claude.complete(
        system=ROUTING_SYSTEM,
        user=build_routing_user_message(
            question,
            earliest_date=coverage.earliest_date,
            latest_date=coverage.latest_date,
            client_start=client_start,
            client_end=client_end,
        ),
    )
    payload = _parse_json_object(raw)
    routed = RoutedQuery.model_validate(payload)
    if routed.error:
        raise ValueError(routed.error)
    if routed.intent is None or routed.time_range is None:
        raise ValueError("routing response missing intent or time_range")
    return routed


def _parse_json_object(raw: str) -> dict:
    text = raw.strip()
    text = _JSON_FENCE.sub("", text).strip()
    start = text.find("{")
    end = text.rfind("}")
    if start < 0 or end < 0 or end < start:
        raise json.JSONDecodeError("No JSON object found", text, 0)
    return json.loads(text[start : end + 1])
