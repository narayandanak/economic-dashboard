# India Economic Dashboard

This workspace contains a Python-first starter project for an India economic dashboard that reflects the final data taxonomy you outlined.

## What is included

- A structured catalog of India macro and market series grouped into:
  - Economic activity and government revenue
  - Inflation
  - Monetary policy, interest rates, and liquidity
  - Credit cycle
  - Banking system health
  - Capital flows
- A dedicated list of derived indicators for later modelling and risk analysis
- A Python entry point for generating the catalog and preparing future cloud storage integration

## Repository and data architecture

- Code repository: GitHub
- Data storage: Cloudflare R2
- Processing approach: keep raw source series and derived indicators clearly separated, while tracking both in a single catalog
- Storage layout:
  - Raw bucket: india-economic-raw
  - Derived bucket: india-economic-derived
  - Example key pattern: raw/economic-activity-and-government-revenue/real-gdp-growth.parquet

## Files

- [main.py](main.py)
- [src/india_dashboard_catalog.py](src/india_dashboard_catalog.py)
- [src/r2_client.py](src/r2_client.py)
- [data/india_data_catalog.csv](data/india_data_catalog.csv)

## How to run

Run the project from the repository root with:

```bash
python main.py
```

## Next steps

1. Create a Cloudflare account and an R2 bucket for raw and derived datasets.
2. Copy [.env.example](.env.example) to .env and fill in your R2 credentials.
3. Replace placeholder data loading logic with real ingestion pipelines.
4. Add charting and dashboard views for the highest-priority indicators.
