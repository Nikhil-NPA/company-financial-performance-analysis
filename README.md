# Company Financial Performance Analysis

An end-to-end financial analytics project that generates synthetic company financials in Python, loads and validates them into a local SQLite database with SQL views, and visualizes executive KPIs and department P&L performance in Power BI Desktop. The interactive report lives at `powerbi/company_financial_performance.pbix`, and all figures in this repository use a synthetic dataset created for portfolio and modeling practice.

## Architecture & Data Flow

```text
Python (src/generate_data.py)
  └─> data/raw/
        └─> Python ETL (src/etl_load.py)
              ├─> sql/01_schema.sql & sql/02_kpi_views.sql
              ├─> data/processed/finance.db (SQLite)
              └─> data/processed/fact_financials_pbi.csv
                    └─> Power BI Desktop (powerbi/company_financial_performance.pbix)