from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from google.auth.transport.requests import Request
from google.auth.exceptions import RefreshError
import io


SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
TOKEN_FILE = Path(__file__).resolve().parents[1] / "data" / "token.json"
CREDENTIALS_FILE = os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "")


def get_credentials() -> Optional[Credentials]:
    if not CREDENTIALS_FILE:
        return None

    if not Path(CREDENTIALS_FILE).exists():
        return None

    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    if not creds or not creds.valid:
        try:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                return None
        except RefreshError:
            return None

    return creds


def list_drive_files(folder_id: Optional[str] = None) -> list[dict]:
    creds = get_credentials()
    if not creds:
        return []

    service = build("drive", "v3", credentials=creds)
    query = "mimeType != 'application/vnd.google-apps.folder'"
    if folder_id:
        query = f"'{folder_id}' in parents and {query}"

    results = (
        service.files()
        .list(
            q=query,
            fields="files(id, name, mimeType, webViewLink)",
            pageSize=100,
        )
        .execute()
    )
    return results.get("files", [])


def download_drive_file(file_id: str, destination: Path) -> Path:
    creds = get_credentials()
    if not creds:
        raise RuntimeError("Google Drive credentials are not available. Provide a service account JSON file.")

    service = build("drive", "v3", credentials=creds)
    request = service.files().get_media(fileId=file_id)
    fh = io.BytesIO()
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while not done:
        status, done = downloader.next_chunk()

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(fh.getvalue())
    return destination
