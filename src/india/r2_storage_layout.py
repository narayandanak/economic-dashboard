from __future__ import annotations

RAW_BUCKET = "india-economic-raw"
DERIVED_BUCKET = "india-economic-derived"


def get_storage_key(group: str, item: str, is_derived: bool) -> str:
    prefix = "derived" if is_derived else "raw"
    normalized_group = (
        group.lower()
        .replace("&", "and")
        .replace("/", "-")
        .replace(",", "")
        .replace(" ", "-")
    )
    normalized_item = (
        item.lower()
        .replace("/", "-")
        .replace(" ", "-")
        .replace("&", "and")
        .replace("–", "-")
        .replace("(", "")
        .replace(")", "")
        .replace(".", "")
    )
    return f"{prefix}/{normalized_group}/{normalized_item}.parquet"


def get_storage_bucket(is_derived: bool) -> str:
    return DERIVED_BUCKET if is_derived else RAW_BUCKET
