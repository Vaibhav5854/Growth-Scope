# GrowthScope | E-Commerce Growth & Customer Retention Analytics

**How much of Olist’s monthly sales growth comes from returning customers?**

GrowthScope uses the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) to study repeat purchases, sales growth and the delivery experience. The goal is to help a growth team decide where to focus its next retention experiment.

**Current stage** · Data quality assessment with Python and pandas  
**Planned work** · SQL analysis, customer cohorts, RFM segmentation and a Power BI dashboard

## What the data quality checks revealed

A missing delivery date can mean different things depending on the order status. I grouped missing timestamps by status to distinguish orders still in transit from records that need investigation.

| Order status | Missing approval date | Missing carrier handoff date | Missing customer delivery date |
| --- | ---: | ---: | ---: |
| Delivered | 14 | 2 | 8 |
| Shipped | 0 | 0 | 1,107 |
| Canceled | 141 | 550 | 619 |
| Unavailable | 0 | 609 | 609 |

*Selected statuses from the missing-value audit. Each column counts missing fields independently. An order can appear in more than one column.*

**Why this matters for delivery analysis**  
A shipped order may still be in transit. Counting all 1,107 missing delivery dates in that group as late deliveries would mix open orders with completed ones. The eight delivered orders without a delivery timestamp need a separate quality flag because their actual delivery time is unknown.

**Why this matters for customer reviews**  
The reviews table contains 87,656 records without a review title. A title is optional for rating analysis. Dropping those rows would discard any valid scores they contain.

## Proposed measurement rules

| Business question | Metric | Definition |
| --- | --- | --- |
| Are customers coming back? | 90-day repeat purchase rate | Share of first-time buyers who place another qualifying order within 90 days. Include only buyers with 90 days of follow-up. |
| How much do repeat buyers contribute? | Returning-customer sales share | Item sales from orders after a customer’s first qualifying order divided by total item sales in the month. |
| Does delivery performance relate to repeat purchases? | Repeat purchase gap | Difference in 90-day repeat rates between customers whose first order arrived on time and those whose first order arrived late. |

A qualifying order is a delivered order. Purchase dates determine order sequence. Customers are identified by `customer_unique_id` so that separate orders from the same buyer can be linked. Item sales exclude freight and represent merchandise value, not Olist’s platform revenue.

For the delivery comparison, orders with unknown delivery timing will be reported separately. Any difference in repeat rates will be treated as an association. A controlled experiment would be needed to estimate the effect of an intervention.

## Project roadmap

- [x] Profile missing values across order timestamps and review fields.
- [x] Break down missing timestamps by order status.
- [ ] Validate duplicate keys, date sequences and relationships between tables.
- [ ] Build an order-level SQL dataset and reconcile sales totals before and after joins.
- [ ] Split monthly sales between first and repeat orders.
- [ ] Build monthly retention cohorts and compare first-order delivery experiences.
- [ ] Segment customers by recency, frequency and monetary value (RFM).
- [ ] Publish a Power BI dashboard and recommend a retention experiment.

## Data and license

The source data is available from [Olist on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). Refer to the dataset page for its usage terms and the [repository license](LICENSE) for the project code.

## Author

**Vaibhav Raj** · [GitHub](https://github.com/Vaibhav5854) · [LinkedIn](https://www.linkedin.com/in/vaibhavraj7/)
