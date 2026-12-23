# Decision brief | Where should the next growth budget go?

**Decision owner** · Head of Growth, with operations and finance  
**Objective** · Decide whether to prioritize acquiring first-time buyers, encouraging repeat purchases or improving fulfilment. Rank proposals by expected additional contribution after variable and program costs, subject to customer experience and operational capacity.

**First question** · Between January–June 2017 and January–June 2018, did merchandise sales grow mainly through larger baskets, additional orders from buyers in their first observed month, or purchases from buyers who had bought in an earlier month?

**My prediction before opening the notebook**  
_Write one sentence here._

## What the data can establish

GMV = distinct active buyers × orders per active buyer × average merchandise value per order.

We can also split GMV into two mutually exclusive groups at the buyer-month level. Each order belongs either to the buyer's first observed purchase month or a later month. Compare the change in the value of each group across the same months of two years. A buyer can move from the first group to the second in a later month.

Use Jan 2017–Aug 2018 for monthly sales. For growth comparisons begin with the first six months of each year. This avoids comparing an incomplete 2018 with a full 2017 and reduces differences in seasonality. The amount of prior history available still differs, and the extract may miss orders near its end.

## Work plan

| Stage | Evidence | Decision or output |
|---|---|---|
| 1. Business health | Observed | Break down GMV growth by buyer history, order volume and basket value. |
| 2. Customer behaviour | Observed | Compare 30/60/90-day repeat cohorts with equal observation windows. Inspect recency, frequency and spend before defining segments. |
| 3. Operations | Observed | Compare cancellations, seller performance and review timing across states. Check delay severity and seller mix. |
| 4. Acquisition and funnel | Simulated unless event logs are supplied | Model channel spend and visit-to-checkout drop-offs in separate scenario tables. Keep the real order-to-delivery funnel distinct. |
| 5. Pricing and unit economics | Observed baskets plus explicit assumptions | Stress-test discounts, take rate, fulfilment subsidy, customer acquisition cost and break-even order frequency. |
| 6. Market expansion | Observed demand plus dated external research | Identify two regions to investigate. Check competitor offers, local operating costs and service feasibility before recommending an expansion. |
| 7. Experiment and action plan | Proposal | Select one intervention, define eligibility and guardrails, size the test, build an executive dashboard and present a 30/60/90-day plan. |

## Evidence rules

Use BRL for Olist. Give any separate India case its own assumptions and currency. Record publisher, date, URL, geography and measurement period for external comparisons. Do not merge simulated customer behaviour into historical outcome tables. No achieved uplift, retention gains or profit claims without evidence.
