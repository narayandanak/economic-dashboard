# India Economic Dashboard

This workspace now contains a starter project for an India economic dashboard that reflects the final data taxonomy you outlined.

## What is included

- A structured catalog of India macro and market series grouped into:
  - Economic activity and government revenue
  - Inflation
  - Monetary policy, interest rates, and liquidity
  - Credit cycle
  - Banking system health
  - Capital flows
- A dedicated list of derived indicators for later modelling and risk analysis
- A notebook scaffold for exploration and future integration with Cloudflare R2 storage

## Repository and data architecture

- Code repository: GitHub
- Data storage: Cloudflare R2
- Processing approach: keep raw source series and derived indicators clearly separated, while tracking both in a single catalog
- Storage layout:
  - Raw bucket: india-economic-raw
  - Derived bucket: india-economic-derived
  - Example key pattern: raw/economic-activity-and-government-revenue/real-gdp-growth.parquet

## Files

- [notebooks/india_economic_dashboard.ipynb](notebooks/india_economic_dashboard.ipynb)
- [src/india_dashboard_catalog.py](src/india_dashboard_catalog.py)
- [data/india_data_catalog.csv](data/india_data_catalog.csv)

## Next steps

1. Connect the notebook to Cloudflare R2 buckets for raw and derived datasets.
2. Replace placeholder data loading logic with real ingestion pipelines.
3. Add charting and dashboard views for the highest-priority indicators.
