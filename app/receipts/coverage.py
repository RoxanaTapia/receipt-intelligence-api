"""Receipt coverage metadata for debug endpoints (#6).

Story: a caller asks which files loaded and the date span.
Steps: load the receipts, drop duplicates, then report counts and dates.
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

from app.analytics_models import ReceiptCoverageResponse
from app.config import get_receipt_data_path
from app.receipts.load import load_receipts
from app.spending.totals import deduplicate_receipts


def receipt_coverage(data_path: Path | None = None) -> ReceiptCoverageResponse:
    """Summarize on-disk receipt files and dedup outcomes for observability."""
    directory = data_path or get_receipt_data_path()
    loaded = load_receipts(directory)
    winners, dedup_meta = deduplicate_receipts(loaded)

    dates = [date.fromisoformat(item.receipt.date) for item in winners]
    line_item_count = sum(len(item.receipt.line_items) for item in winners)

    return ReceiptCoverageResponse(
        data_path=str(directory),
        data_path_exists=directory.is_dir(),
        files_loaded=len(loaded),
        logical_receipt_count=len(winners),
        line_item_count=line_item_count,
        earliest_date=min(dates) if dates else None,
        latest_date=max(dates) if dates else None,
        loaded_files=[item.path.name for item in loaded],
        deduplication=dedup_meta,
    )
