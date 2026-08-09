from __future__ import annotations

from pathlib import Path

import pandas as pd

from india.r2_storage_layout import get_storage_bucket, get_storage_key


RAW_SERIES = [
    {"item": "Real GDP Growth", "group": "Economic Activity & Government Revenue", "data_type": "Raw", "frequency": "Quarterly", "relevance": "Very High", "meaning": "Inflation-adjusted economic growth", "source": "MOSPI", "is_derived": False},
    {"item": "Nominal GDP", "group": "Economic Activity & Government Revenue", "data_type": "Raw", "frequency": "Quarterly", "relevance": "Very High", "meaning": "Current-price size of economy", "source": "MOSPI", "is_derived": False},
    {"item": "IIP Growth", "group": "Economic Activity & Government Revenue", "data_type": "Raw", "frequency": "Monthly", "relevance": "Very High", "meaning": "Industrial production momentum", "source": "MOSPI", "is_derived": False},
    {"item": "GST Gross Collections", "group": "Economic Activity & Government Revenue", "data_type": "Raw", "frequency": "Monthly", "relevance": "Very High", "meaning": "High-frequency indicator of economic activity and formalization", "source": "GST / Govt.", "is_derived": False},
    {"item": "GST Domestic Collections", "group": "Economic Activity & Government Revenue", "data_type": "Raw", "frequency": "Monthly", "relevance": "Very High", "meaning": "Domestic economic activity", "source": "GST / Govt.", "is_derived": False},
    {"item": "GST Import Collections", "group": "Economic Activity & Government Revenue", "data_type": "Raw", "frequency": "Monthly", "relevance": "High", "meaning": "Import activity and tax contribution", "source": "GST / Govt.", "is_derived": False},
    {"item": "Income-tax Collections", "group": "Economic Activity & Government Revenue", "data_type": "Raw", "frequency": "Monthly", "relevance": "Medium", "meaning": "Income/profit and government revenue momentum", "source": "CBDT / Govt.", "is_derived": False},
    {"item": "Unemployment Rate", "group": "Economic Activity & Government Revenue", "data_type": "Raw", "frequency": "Monthly", "relevance": "Very High", "meaning": "Labour-market health and economic slack", "source": "CMIE / PLFS", "is_derived": False},
    {"item": "CPI Inflation", "group": "Inflation", "data_type": "Raw", "frequency": "Monthly", "relevance": "Very High", "meaning": "Consumer-price pressure", "source": "MOSPI", "is_derived": False},
    {"item": "Core CPI Inflation", "group": "Inflation", "data_type": "Raw/Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Underlying inflation pressure", "source": "MOSPI", "is_derived": False},
    {"item": "Repo Rate", "group": "Monetary Policy, Interest Rates & Liquidity", "data_type": "Raw", "frequency": "Daily", "relevance": "Very High", "meaning": "RBI policy rate", "source": "RBI", "is_derived": False},
    {"item": "System Liquidity", "group": "Monetary Policy, Interest Rates & Liquidity", "data_type": "Raw", "frequency": "Daily", "relevance": "Very High", "meaning": "Banking-system liquidity surplus/deficit", "source": "RBI", "is_derived": False},
    {"item": "M3 Growth", "group": "Monetary Policy, Interest Rates & Liquidity", "data_type": "Raw", "frequency": "Monthly", "relevance": "Very High", "meaning": "Broad-money expansion", "source": "RBI", "is_derived": False},
    {"item": "10Y India G-Sec Yield", "group": "Monetary Policy, Interest Rates & Liquidity", "data_type": "Raw", "frequency": "Daily", "relevance": "Very High", "meaning": "Long-term sovereign borrowing cost", "source": "RBI / FBIL", "is_derived": False},
    {"item": "USD/INR", "group": "Monetary Policy, Interest Rates & Liquidity", "data_type": "Raw", "frequency": "Daily", "relevance": "Very High", "meaning": "Rupee strength / external pressure", "source": "RBI", "is_derived": False},
    {"item": "FX Reserves", "group": "Monetary Policy, Interest Rates & Liquidity", "data_type": "Raw", "frequency": "Weekly", "relevance": "Very High", "meaning": "External liquidity buffer", "source": "RBI", "is_derived": False},
    {"item": "Total Bank Credit", "group": "Credit Cycle", "data_type": "Raw", "frequency": "Monthly", "relevance": "Very High", "meaning": "Total banking-sector lending", "source": "RBI", "is_derived": False},
    {"item": "Bank Credit Growth", "group": "Credit Cycle", "data_type": "Raw/Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Pace of credit expansion", "source": "RBI", "is_derived": False},
    {"item": "Deposit Growth", "group": "Credit Cycle", "data_type": "Raw/Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Growth of bank funding", "source": "RBI", "is_derived": False},
    {"item": "Agriculture Credit Growth", "group": "Credit Cycle", "data_type": "Raw/Derived", "frequency": "Monthly", "relevance": "Medium", "meaning": "Credit availability to agriculture", "source": "RBI", "is_derived": False},
    {"item": "Industry Credit Growth", "group": "Credit Cycle", "data_type": "Raw/Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Business/industrial credit cycle", "source": "RBI", "is_derived": False},
    {"item": "Services Credit Growth", "group": "Credit Cycle", "data_type": "Raw/Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Services-sector financing", "source": "RBI", "is_derived": False},
    {"item": "Personal Credit Growth", "group": "Credit Cycle", "data_type": "Raw/Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Household/consumer borrowing", "source": "RBI", "is_derived": False},
    {"item": "Gross NPA Ratio", "group": "Banking System Health", "data_type": "Raw", "frequency": "Quarterly", "relevance": "Very High", "meaning": "Overall banking asset-quality stress", "source": "RBI", "is_derived": False},
    {"item": "Net NPA Ratio", "group": "Banking System Health", "data_type": "Raw", "frequency": "Quarterly", "relevance": "Very High", "meaning": "NPAs after provisions", "source": "RBI", "is_derived": False},
    {"item": "PSU Bank Gross NPA Ratio", "group": "Banking System Health", "data_type": "Raw", "frequency": "Quarterly", "relevance": "Very High", "meaning": "Asset-quality stress in public-sector banks", "source": "RBI", "is_derived": False},
    {"item": "Private Bank Gross NPA Ratio", "group": "Banking System Health", "data_type": "Raw", "frequency": "Quarterly", "relevance": "Very High", "meaning": "Asset-quality stress in private banks", "source": "RBI", "is_derived": False},
    {"item": "Slippage Ratio", "group": "Banking System Health", "data_type": "Raw", "frequency": "Quarterly", "relevance": "Very High", "meaning": "New loans becoming NPAs", "source": "RBI", "is_derived": False},
    {"item": "Provision Coverage Ratio", "group": "Banking System Health", "data_type": "Raw", "frequency": "Quarterly", "relevance": "Very High", "meaning": "Bank protection against bad loans", "source": "RBI", "is_derived": False},
    {"item": "FII/FPI Gross Buy", "group": "Capital Flows", "data_type": "Raw", "frequency": "Daily", "relevance": "High", "meaning": "Foreign institutional purchases", "source": "NSE / SEBI", "is_derived": False},
    {"item": "FII/FPI Gross Sell", "group": "Capital Flows", "data_type": "Raw", "frequency": "Daily", "relevance": "High", "meaning": "Foreign institutional sales", "source": "NSE / SEBI", "is_derived": False},
    {"item": "DII Gross Buy", "group": "Capital Flows", "data_type": "Raw", "frequency": "Daily", "relevance": "High", "meaning": "Domestic institutional purchases", "source": "NSE", "is_derived": False},
    {"item": "DII Gross Sell", "group": "Capital Flows", "data_type": "Raw", "frequency": "Daily", "relevance": "High", "meaning": "Domestic institutional sales", "source": "NSE", "is_derived": False},
]

DERIVED_INDICATORS = [
    {"item": "Real Policy Rate", "group": "Monetary Policy, Interest Rates & Liquidity", "data_type": "Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Monetary tightness after inflation", "source": "Repo − CPI", "is_derived": True, "derived_from": "Repo Rate, CPI Inflation"},
    {"item": "Real 10Y G-Sec Yield", "group": "Monetary Policy, Interest Rates & Liquidity", "data_type": "Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Real long-term interest rate", "source": "10Y G-Sec − CPI", "is_derived": True, "derived_from": "10Y India G-Sec Yield, CPI Inflation"},
    {"item": "10Y–Repo Spread", "group": "Monetary Policy, Interest Rates & Liquidity", "data_type": "Derived", "frequency": "Daily", "relevance": "Very High", "meaning": "Relationship between long- and short-term rates", "source": "Derived", "is_derived": True, "derived_from": "10Y India G-Sec Yield, Repo Rate"},
    {"item": "Credit/GDP", "group": "Credit Cycle", "data_type": "Derived", "frequency": "Quarterly", "relevance": "Very High", "meaning": "Banking credit relative to economic size", "source": "RBI + MOSPI", "is_derived": True, "derived_from": "Total Bank Credit, Nominal GDP"},
    {"item": "Change in Credit/GDP", "group": "Credit Cycle", "data_type": "Derived", "frequency": "Quarterly", "relevance": "Very High", "meaning": "Direction/acceleration of financial cycle", "source": "Derived", "is_derived": True, "derived_from": "Credit/GDP"},
    {"item": "Personal Credit Share", "group": "Credit Cycle", "data_type": "Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Household share of banking credit", "source": "RBI", "is_derived": True, "derived_from": "Personal Credit Growth, Total Bank Credit"},
    {"item": "Industry Credit Share", "group": "Credit Cycle", "data_type": "Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Industry share of banking credit", "source": "RBI", "is_derived": True, "derived_from": "Industry Credit Growth, Total Bank Credit"},
    {"item": "Incremental Credit Allocation", "group": "Credit Cycle", "data_type": "Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Where new credit is flowing", "source": "RBI", "is_derived": True, "derived_from": "Agriculture Credit Growth, Industry Credit Growth, Services Credit Growth, Personal Credit Growth"},
    {"item": "GST YoY Growth", "group": "Economic Activity & Government Revenue", "data_type": "Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Year-on-year growth in GST collections", "source": "Derived", "is_derived": True, "derived_from": "GST Gross Collections"},
    {"item": "GST 3M Growth", "group": "Economic Activity & Government Revenue", "data_type": "Derived", "frequency": "Monthly", "relevance": "Very High", "meaning": "Three-month growth rate in GST collections", "source": "Derived", "is_derived": True, "derived_from": "GST Gross Collections"},
    {"item": "FII 5D", "group": "Capital Flows", "data_type": "Derived", "frequency": "Daily", "relevance": "Very High", "meaning": "Short-term foreign-flow momentum", "source": "Derived", "is_derived": True, "derived_from": "FII/FPI Net Flow"},
    {"item": "FII 1M", "group": "Capital Flows", "data_type": "Derived", "frequency": "Daily", "relevance": "Very High", "meaning": "One-month foreign-flow trend", "source": "Derived", "is_derived": True, "derived_from": "FII/FPI Net Flow"},
    {"item": "FII 3M", "group": "Capital Flows", "data_type": "Derived", "frequency": "Daily", "relevance": "Very High", "meaning": "Medium-term foreign-flow trend/reversal", "source": "Derived", "is_derived": True, "derived_from": "FII/FPI Net Flow"},
    {"item": "DII 1M", "group": "Capital Flows", "data_type": "Derived", "frequency": "Daily", "relevance": "Very High", "meaning": "One-month domestic-flow trend", "source": "Derived", "is_derived": True, "derived_from": "DII Net Flow"},
    {"item": "DII 3M", "group": "Capital Flows", "data_type": "Derived", "frequency": "Daily", "relevance": "Very High", "meaning": "Medium-term domestic-flow trend", "source": "Derived", "is_derived": True, "derived_from": "DII Net Flow"},
    {"item": "FII + DII", "group": "Capital Flows", "data_type": "Derived", "frequency": "Daily", "relevance": "Very High", "meaning": "Combined institutional equity flow", "source": "Derived", "is_derived": True, "derived_from": "FII/FPI Net Flow, DII Net Flow"},
]


def build_catalog_dataframe() -> pd.DataFrame:
    rows = []
    for row in [*RAW_SERIES, *DERIVED_INDICATORS]:
        rows.append(
            {
                **row,
                "catalog_type": "Derived" if row["is_derived"] else "Raw",
                "r2_bucket": get_storage_bucket(row["is_derived"]),
                "r2_key": get_storage_key(row["group"], row["item"], row["is_derived"]),
            }
        )
    return pd.DataFrame(rows)


def save_catalog(output_path: str | Path | None = None) -> Path:
    repo_root = Path(__file__).resolve().parents[2]
    output_path = Path(output_path or repo_root / "data" / "india_data_catalog.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df = build_catalog_dataframe()
    df.to_csv(output_path, index=False)
    return output_path


if __name__ == "__main__":
    print(save_catalog())
