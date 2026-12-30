from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / "data" / "raw" / "financials_raw.csv"


def generate_financial_data(seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    periods = pd.date_range("2024-01-01", periods=24, freq="MS")
    departments = [
        ("Enterprise Sales", 0.38, 0.22),
        ("Cloud Platform", 0.32, 0.35),
        ("SMB Operations", 0.18, 0.28),
        ("Advisory Services", 0.12, 0.18),
    ]

    rows = []
    for idx, dt in enumerate(periods):
        growth_factor = (1.018 ** idx)
        seasonality = 1.12 if dt.month in (11, 12) else (0.93 if dt.month in (1, 2) else 1.0)

        for dept, rev_share, cogs_ratio in departments:
            base_rev = 250_000 * rev_share * growth_factor * seasonality
            revenue = round(float(base_rev * rng.uniform(0.92, 1.08)), 2)

            cogs = round(float(revenue * (cogs_ratio * rng.uniform(0.94, 1.06))), 2)
            rd_spend = round(float(revenue * rng.uniform(0.10, 0.15)), 2)
            sm_spend = round(float(revenue * rng.uniform(0.12, 0.18)), 2)
            ga_spend = round(float(revenue * rng.uniform(0.06, 0.10)), 2)
            depreciation = round(float(revenue * 0.03), 2)
            interest_tax = round(float(revenue * 0.04), 2)
            capex = round(float(revenue * rng.uniform(0.04, 0.09)), 2)

            rows.append({
                "period_date": dt.strftime("%Y-%m-%d"),
                "department": dept,
                "currency": "USD",
                "revenue": revenue,
                "cogs": cogs,
                "rd_spend": rd_spend,
                "sm_spend": sm_spend,
                "ga_spend": ga_spend,
                "depreciation": depreciation,
                "interest_tax": interest_tax,
                "capex": capex,
            })

    return pd.DataFrame(rows)


if __name__ == "__main__":
    RAW_PATH.parent.mkdir(parents=True, exist_ok=True)
    df = generate_financial_data()
    df.to_csv(RAW_PATH, index=False)
    print(f"Wrote {len(df)} rows to {RAW_PATH}")