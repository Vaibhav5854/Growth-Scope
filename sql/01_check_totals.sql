-- Optional MySQL 8 practice. Use an existing practice schema.
-- After running Python, use the Workbench Table Data Import Wizard to load
-- results/orders_for_sql.csv into a NEW table called gl_sales_lab1.
-- First row is a header. Keep the first five columns as text, gmv_cents as BIGINT.
-- If you have already imported this file, do not append it a second time.

SELECT COUNT(*) AS row_count_check,
       COUNT(DISTINCT order_id) AS unique_orders,
       ROUND(SUM(gmv_cents) / 100.0, 2) AS gmv_brl,
       ROUND(AVG(gmv_cents) / 100.0, 2) AS aov_brl
FROM gl_sales_lab1;

-- Reproduce the monthly summary before changing filters.
SELECT purchase_month,
       COUNT(*) AS orders,
       COUNT(DISTINCT buyer_id) AS buyers,
       ROUND(SUM(gmv_cents) / 100.0, 2) AS gmv_brl,
       ROUND(100.0 * SUM(CASE WHEN buyer_segment='returning' THEN gmv_cents ELSE 0 END)
             / NULLIF(SUM(gmv_cents), 0), 3) AS returning_gmv_pct
FROM gl_sales_lab1
GROUP BY purchase_month
ORDER BY purchase_month;

-- Your turn. Filter each year to January through June.
-- Group by year, count distinct buyers, and calculate each segment's GMV.
-- Check your result against first_half.csv.
