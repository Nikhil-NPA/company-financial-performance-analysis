DROP TABLE IF EXISTS fact_financials;

CREATE TABLE fact_financials (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    period_date TEXT NOT NULL,
    fiscal_year INTEGER NOT NULL,
    fiscal_month INTEGER NOT NULL,
    department TEXT NOT NULL,
    currency TEXT NOT NULL DEFAULT 'USD',
    revenue REAL NOT NULL CHECK (revenue >= 0),
    cogs REAL NOT NULL CHECK (cogs >= 0),
    rd_spend REAL NOT NULL CHECK (rd_spend >= 0),
    sm_spend REAL NOT NULL CHECK (sm_spend >= 0),
    ga_spend REAL NOT NULL CHECK (ga_spend >= 0),
    depreciation REAL NOT NULL CHECK (depreciation >= 0),
    interest_tax REAL NOT NULL CHECK (interest_tax >= 0),
    capex REAL NOT NULL CHECK (capex >= 0),
    gross_profit REAL NOT NULL,
    opex_total REAL NOT NULL,
    ebitda REAL NOT NULL,
    net_income REAL NOT NULL,
    free_cash_flow REAL NOT NULL,
    UNIQUE (period_date, department)
);

CREATE INDEX idx_fact_financials_period ON fact_financials(period_date);
CREATE INDEX idx_fact_financials_dept ON fact_financials(department);