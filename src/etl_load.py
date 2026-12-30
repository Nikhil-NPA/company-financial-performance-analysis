from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_CSV = BASE_DIR / "data" / "raw" / "financials_raw.csv"
DB_PATH = BASE_DIR / "data" / "processed" / "finance.db"
PBI_CSV = BASE_DIR / "data" / "processed" / "fact_financials_pbi.csv"
SCHEMA_SQL = BASE_DIR / "sql" / "01_schema.sql"
VIEWS_SQL = BASE_DIR / "sql" / "02_kpi_views.sql"


def run_etl() -> None:
    df = pd.read_csv(RAW_CSV)
    df["period_dt"] = pd.to_datetime(df["period_date"])
    df["fiscal_year"] = df["period_dt"].dt.year
    df["fiscal_month"] = df["period_dt"].dt.month
    df["department"] = df["department"].str.strip()

    numeric_cols = [
        "revenue", "cogs", "rd_spend", "sm_spend",
        "ga_spend", "depreciation", "interest_tax", "capex",
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0.0)

    df["gross_profit"] = (df["revenue"] - df["cogs"]).round(2)
    df["opex_total"] = (df["rd_spend"] + df["sm_spend"] + df["ga_spend"]).round(2)
    df["ebitda"] = (df["gross_profit"] - df["opex_total"] + df["depreciation"]).round(2)
    df["net_income"] = (df["ebitda"] - df["depreciation"] - df["interest_tax"]).round(2)
    df["free_cash_flow"] = (df["net_income"] + df["depreciation"] - df["capex"]).round(2)

    cols = [
        "period_date", "fiscal_year", "fiscal_month", "department", "currency",
        "revenue", "cogs", "rd_spend", "sm_spend", "ga_spend",
        "depreciation", "interest_tax", "capex",
        "gross_profit", "opex_total", "ebitda", "net_income", "free_cash_flow",
    ]
    clean_df = df[cols].sort_values(["period_date", "department"]).reset_index(drop=True)

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.executescript(SCHEMA_SQL.read_text(encoding="utf-8"))
        clean_df.to_sql("fact_financials", conn, if_exists="append", index=False)
        conn.executescript(VIEWS_SQL.read_text(encoding="utf-8"))

    clean_df.to_csv(PBI_CSV, index=False)
    print(f"Loaded {len(clean_df)} rows into {DB_PATH} and exported {PBI_CSV}")


if __name__ == "__main__":
    run_etl()