from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.append(str(SRC))

from india_dashboard_catalog import build_catalog_dataframe, save_catalog
from r2_client import get_r2_settings, validate_r2_settings


def main() -> None:
    catalog = build_catalog_dataframe()
    output_path = save_catalog()

    print(f"Catalog rows: {len(catalog)}")
    print(f"Catalog saved to: {output_path}")
    print("R2 configuration:")
    print(get_r2_settings())

    missing = validate_r2_settings()
    if missing:
        print(f"Missing R2 values: {', '.join(missing)}")
    else:
        print("R2 configuration is complete.")


if __name__ == "__main__":
    main()
