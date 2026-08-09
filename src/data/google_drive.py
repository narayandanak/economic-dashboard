from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from data.google_drive_api import download_drive_file, list_drive_files


def get_data_dir() -> Path:
    return Path(__file__).resolve().parents[1] / "data"


def get_google_drive_folder() -> Optional[Path]:
    raw_value = os.getenv("GOOGLE_DRIVE_FOLDER", "").strip()
    if not raw_value:
        return None
    return Path(raw_value).expanduser()


def resolve_data_file(filename: str) -> Path:
    local_path = get_data_dir() / filename
    if local_path.exists():
        return local_path

    drive_folder = get_google_drive_folder()
    if drive_folder is not None:
        candidate = drive_folder / filename
        if candidate.exists():
            return candidate

    return local_path


def list_available_data_files() -> list[str]:
    data_dir = get_data_dir()
    files = sorted([p.name for p in data_dir.glob("*") if p.is_file()])

    drive_folder = get_google_drive_folder()
    if drive_folder is not None:
        if drive_folder.exists():
            files.extend(sorted([p.name for p in drive_folder.glob("*") if p.is_file()]))
        files = sorted(set(files))

    folder_id = os.getenv("GOOGLE_DRIVE_FOLDER_ID", "").strip()
    if folder_id:
        drive_files = list_drive_files(folder_id)
        names = [item.get("name", "") for item in drive_files if item.get("name")]
        files.extend(names)
        files = sorted(set(files))

    return files
