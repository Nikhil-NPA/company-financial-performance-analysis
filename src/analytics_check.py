from pathlib import Path
import sqlite3
import pandas as pd

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "processed" / "finance.db"

with sqlite3.connect(DB_PATH) as conn:
    summary = pd.read_sql_query(
        """
        SELECT period_date, revenue, gross_margin_pct, ebitda_margin_pct, net_income, yoy_revenue_growth_pct
        FROM vw_monthly_pnl
        ORDER BY period_date DESC
        LIMIT 6
        """,
        conn,
    )
print(summary.to_string(index=False))