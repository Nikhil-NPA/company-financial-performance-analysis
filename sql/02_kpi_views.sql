DROP VIEW IF EXISTS vw_monthly_pnl;
CREATE VIEW vw_monthly_pnl AS
WITH monthly AS (
    SELECT
        period_date,
        SUM(revenue) AS revenue,
        SUM(cogs) AS cogs,
        SUM(gross_profit) AS gross_profit,
        SUM(opex_total) AS opex_total,
        SUM(ebitda) AS ebitda,
        SUM(net_income) AS net_income,
        SUM(free_cash_flow) AS free_cash_flow
    FROM fact_financials
    GROUP BY period_date
)
SELECT
    period_date,
    revenue,
    cogs,
    gross_profit,
    ROUND(CAST(gross_profit AS REAL) / NULLIF(revenue, 0) * 100, 2) AS gross_margin_pct,
    opex_total,
    ebitda,
    ROUND(CAST(ebitda AS REAL) / NULLIF(revenue, 0) * 100, 2) AS ebitda_margin_pct,
    net_income,
    free_cash_flow,
    ROUND(
        (revenue - LAG(revenue, 1) OVER (ORDER BY period_date))
        / NULLIF(LAG(revenue, 1) OVER (ORDER BY period_date), 0) * 100,
        2
    ) AS mom_revenue_growth_pct,
    ROUND(
        (revenue - LAG(revenue, 12) OVER (ORDER BY period_date))
        / NULLIF(LAG(revenue, 12) OVER (ORDER BY period_date), 0) * 100,
        2
    ) AS yoy_revenue_growth_pct
FROM monthly;