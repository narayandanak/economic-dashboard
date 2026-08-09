from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import boto3
from botocore.config import Config
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")


def get_r2_settings() -> dict[str, str]:
    return {
        "endpoint_url": os.getenv("R2_ENDPOINT_URL", "").strip(),
        "access_key_id": os.getenv("R2_ACCESS_KEY_ID", "").strip(),
        "secret_access_key": os.getenv("R2_SECRET_ACCESS_KEY", "").strip(),
        "region": os.getenv("R2_REGION", "auto").strip(),
        "bucket": os.getenv("R2_BUCKET", "").strip(),
    }


def validate_r2_settings() -> list[str]:
    settings = get_r2_settings()
    required = ["endpoint_url", "access_key_id", "secret_access_key"]
    return [name for name in required if not settings[name]]


def get_r2_client() -> Any:
    missing = validate_r2_settings()
    if missing:
        missing_names = ", ".join(missing)
        raise RuntimeError(
            "Missing Cloudflare R2 environment variables: "
            f"{missing_names}. Copy .env.example to .env and fill them in."
        )

    settings = get_r2_settings()
    config = Config(signature_version="s3v4")
    return boto3.client(
        "s3",
        endpoint_url=settings["endpoint_url"],
        aws_access_key_id=settings["access_key_id"],
        aws_secret_access_key=settings["secret_access_key"],
        region_name=settings["region"],
        config=config,
    )


def upload_file(local_path: str | Path, bucket: str | None = None, key: str | None = None) -> dict[str, Any]:
    path = Path(local_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    settings = get_r2_settings()
    target_bucket = bucket or settings["bucket"]
    if not target_bucket:
        raise ValueError("R2_BUCKET is not set. Add it to your environment before uploading files.")

    target_key = key or path.name
    client = get_r2_client()
    with path.open("rb") as fh:
        return client.put_object(Bucket=target_bucket, Key=target_key, Body=fh)


if __name__ == "__main__":
    try:
        get_r2_client()
        print("Cloudflare R2 client configured successfully.")
    except RuntimeError as exc:
        print(exc)
