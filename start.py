"""GrowthLens, lab 1. Run from VS Code or use the matching notebook."""
# %% 1. Find the source files
from pathlib import Path
import pandas as pd

ROOT = Path.cwd()
if ROOT.name == "notebooks":
    ROOT = ROOT.parent
if not (ROOT / "data" / "raw").is_dir() and "__file__" in globals():
    ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

def load(table, columns):
    return pd.read_csv(RAW / f"olist_{table}_dataset.csv", usecols=columns)

orders = load("orders", ["order_id", "customer_id", "order_status",
                         "order_purchase_timestamp", "order_delivered_customer_date"])
customers = load("customers", ["customer_id", "customer_unique_id", "customer_state"])
items = load("order_items", ["order_id", "order_item_id", "price", "freight_value"])
payments = load("order_payments", ["order_id", "payment_sequential", "payment_value"])
for name, frame in [("orders", orders), ("customers", customers),
                    ("items", items), ("payments", payments)]:
    print(f"{name:12} {len(frame):>8,} rows")
print(f"Distinct buyer keys: {customers.customer_unique_id.nunique():,}")

# %% 2. Check the grain of each table
assert orders.order_id.is_unique and customers.customer_id.is_unique
assert not items.duplicated(["order_id", "order_item_id"]).any()
assert not payments.duplicated(["order_id", "payment_sequential"]).any()
assert orders.customer_id.isin(customers.customer_id).all()
assert items.order_id.isin(orders.order_id).all()
assert payments.order_id.isin(orders.order_id).all()
assert not customers.customer_unique_id.isna().any()
print("Orders with multiple items:", (items.groupby("order_id").size() > 1).sum())
print("Orders with multiple payment records:", (payments.groupby("order_id").size() > 1).sum())

# %% 3. Bring every table to one row per order
def cents(values):
    return (values * 100).round().astype("int64")

items["item_cents"] = cents(items.price)
items["freight_cents"] = cents(items.freight_value)
payments["paid_cents"] = cents(payments.payment_value)
baskets = items.groupby("order_id", as_index=False).agg(
    gmv_cents=("item_cents", "sum"), freight_cents=("freight_cents", "sum"),
    units=("order_item_id", "size"))
paid = payments.groupby("order_id", as_index=False).agg(paid_cents=("paid_cents", "sum"))
ledger = (orders.merge(customers, on="customer_id", validate="many_to_one")
          .merge(baskets, on="order_id", how="left", validate="one_to_one")
          .merge(paid, on="order_id", how="left", validate="one_to_one"))
assert len(ledger) == len(orders)
assert ledger.gmv_cents.sum() == items.item_cents.sum()
assert ledger.paid_cents.sum() == payments.paid_cents.sum()
print("Ledger rows:", len(ledger))
print("Missing baskets across all statuses:", ledger.gmv_cents.isna().sum())
print("Missing payment totals across all statuses:", ledger.paid_cents.isna().sum())

# %% 4. Define eligible orders and preserve earlier buyer history
ledger["purchase_time"] = pd.to_datetime(ledger.order_purchase_timestamp)
ledger["month"] = ledger.purchase_time.dt.strftime("%Y-%m")
eligible = ledger.order_status.eq("delivered") & ledger.order_delivered_customer_date.notna()
history = ledger.loc[eligible].copy()
assert history.gmv_cents.notna().all()
history["first_month"] = history.groupby("customer_unique_id").month.transform("min")
history["segment"] = "returning"
history.loc[history.month == history.first_month, "segment"] = "new"
sales = history.loc[history.month.between("2017-01", "2018-08")].copy()
sales["gmv_cents"] = sales.gmv_cents.astype("int64")
assert sales.order_id.is_unique
print("Dated deliveries in scope:", len(sales))
print(f"Item GMV: R$ {sales.gmv_cents.sum()/100:,.2f}")
print(f"Item AOV: R$ {sales.gmv_cents.mean()/100:,.2f}")

# %% 5. Build a monthly growth table
monthly = sales.groupby("month").agg(
    buyers=("customer_unique_id", "nunique"), orders=("order_id", "size"),
    gmv_cents=("gmv_cents", "sum"))
for segment in ["new", "returning"]:
    group = sales.loc[sales.segment == segment].groupby("month")
    monthly[segment + "_buyers"] = group.customer_unique_id.nunique().reindex(monthly.index, fill_value=0)
    monthly[segment + "_gmv_cents"] = group.gmv_cents.sum().reindex(monthly.index, fill_value=0)
assert (monthly.new_buyers + monthly.returning_buyers == monthly.buyers).all()
assert (monthly.new_gmv_cents + monthly.returning_gmv_cents == monthly.gmv_cents).all()
monthly["aov_brl"] = (monthly.gmv_cents / 100 / monthly.orders).round(2)
monthly["returning_gmv_pct"] = (100 * monthly.returning_gmv_cents / monthly.gmv_cents).round(3)
monthly["gmv_mom_pct"] = (100 * monthly.gmv_cents.pct_change()).round(2)
for col in ["gmv", "new_gmv", "returning_gmv"]:
    monthly[col + "_brl"] = monthly.pop(col + "_cents") / 100
monthly.to_csv(OUT / "monthly_growth.csv")
print(monthly[["orders", "gmv_brl", "aov_brl", "returning_gmv_pct"]].tail(5).to_string())

# %% 6. Compare the same six months in successive years
h1 = sales.loc[sales.purchase_time.dt.month <= 6].copy()
h1["year"] = h1.purchase_time.dt.year
half = h1.groupby("year").agg(orders=("order_id","size"),
                               buyers=("customer_unique_id","nunique"),
                               gmv_cents=("gmv_cents","sum"))
half["gmv_brl"] = half.pop("gmv_cents") / 100
half["aov_brl"] = (half.gmv_brl / half.orders).round(2)
by_segment = h1.groupby(["year", "segment"]).gmv_cents.sum().unstack(fill_value=0)
half["new_month_gmv_brl"] = by_segment["new"] / 100
half["returning_gmv_brl"] = by_segment["returning"] / 100
half.to_csv(OUT / "first_half.csv")
print(half.to_string())
change = half.loc[2018] - half.loc[2017]
print(f"GMV growth: {100*change.gmv_brl / half.loc[2017,'gmv_brl']:.2f}%")
print(f"Returning buyers' share of added GMV: {100*change.returning_gmv_brl/change.gmv_brl:.2f}%")

# %% 7. Export a compact table for the SQL exercise
detail = sales[["order_id","customer_unique_id","month","segment","customer_state","gmv_cents"]].copy()
detail.columns = ["order_id","buyer_id","purchase_month","buyer_segment","state_code","gmv_cents"]
detail.to_csv(OUT / "orders_for_sql.csv", index=False)
print("Ready for SQL. The detail export contains one row per eligible order.")
