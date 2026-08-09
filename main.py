from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.append(str(SRC))

from india.catalog import build_catalog_dataframe, save_catalog
from data.google_drive import list_available_data_files


def main() -> None:
    catalog = build_catalog_dataframe()
    output_path = save_catalog()

    print(f"Catalog rows: {len(catalog)}")
    print(f"Catalog saved to: {output_path}")
    print("Google Drive data files:")
    print(list_available_data_files())


if __name__ == "__main__":
    main()
