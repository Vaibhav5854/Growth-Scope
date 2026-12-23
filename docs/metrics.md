# Metric notes

| Name | Definition | Interpretation |
|---|---|---|
| Dated order | Delivered status and a recorded arrival timestamp, grouped by purchase month | Completed purchase with delivery evidence |
| Item GMV | Sum of order item prices, excluding freight | Merchandise value before any unobserved returns. Platform revenue requires fee data. |
| AOV | Item GMV / dated orders | Average merchandise value per order |
| Active buyers | Distinct customer_unique_id values in the period | Use customer_id only to link orders and customers. |
| New-month GMV | Value of all eligible orders in each buyer's first observed successful purchase month | A second order in that same month is included. |
| Returning GMV | Value of eligible orders from a buyer with an earlier observed successful purchase month | Does not imply loyalty outside the observed marketplace. |
| Monthly growth | 100 × (current GMV / previous GMV − 1) | Leave the first month's value empty. |
| Returning share of sales | 100 × returning GMV / total GMV for one period | Sales mix |
| Returning contribution to growth | 100 × change in returning GMV / change in total GMV | Undefined for zero total change. Can be negative or above 100% if the groups move in opposite directions. |

## Four tables for this lesson

| File shorthand | One row represents | Key |
|---|---|---|
| orders | One order | order_id |
| customers | One order-linked customer record | customer_id, with customer_unique_id linking purchases across orders |
| order_items | One item line | order_id and order_item_id |
| order_payments | One payment record | order_id and payment_sequential |

Group items and payments independently by order_id before joining to orders. An order with two items and three payment records produces six rows in a direct join. Item totals would triple and payment totals would double. Never add paid amount to merchandise value.

For later work, reviews may repeat per order. Use one documented review-selection rule for each metric. Postal prefixes in geolocation can repeat. Reduce them to a single chosen location before any order-level join.
