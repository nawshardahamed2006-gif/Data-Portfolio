"""Generate a synthetic retail sales dataset (clearly NOT real company data).

Includes a few deliberate data-quality problems (missing values, duplicates,
inconsistent text) so the analysis script has something real to clean.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 3000

products = {
    "Rice 5kg": ("Groceries", 1200),
    "Milk Powder 400g": ("Groceries", 950),
    "Cooking Oil 1L": ("Groceries", 1050),
    "Biscuits Pack": ("Snacks", 180),
    "Chocolate Bar": ("Snacks", 250),
    "Soft Drink 1L": ("Beverages", 320),
    "Bottled Water": ("Beverages", 100),
    "Shampoo": ("Personal Care", 650),
    "Soap": ("Personal Care", 140),
    "Notebook": ("Stationery", 220),
}
names = list(products)
branches = ["Wellawatte", "Colombo 03", "Dehiwala"]
payments = ["Cash", "Card", "Mobile Pay"]

dates = pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 180, N), unit="D")
prod = rng.choice(names, N, p=[.12, .08, .1, .14, .1, .12, .12, .07, .09, .06])
qty = rng.integers(1, 6, N)
unit_price = np.array([products[p][1] for p in prod])
# small random discount on some sales
discount = rng.choice([0, 0.05, 0.10], N, p=[.8, .12, .08])

df = pd.DataFrame({
    "order_id": np.arange(1001, 1001 + N),
    "date": dates.strftime("%Y-%m-%d"),
    "branch": rng.choice(branches, N, p=[.45, .3, .25]),
    "product": prod,
    "category": [products[p][0] for p in prod],
    "quantity": qty,
    "unit_price": unit_price,
    "discount": discount,
    "payment_method": rng.choice(payments, N, p=[.5, .3, .2]),
})

# --- inject messy data on purpose ---
df.loc[rng.choice(N, 40, replace=False), "payment_method"] = None
df.loc[rng.choice(N, 30, replace=False), "branch"] = " wellawatte "
df.loc[rng.choice(N, 25, replace=False), "quantity"] = -1  # invalid entries
df = pd.concat([df, df.sample(20, random_state=1)], ignore_index=True)  # duplicates

df.to_csv("data/sales_raw.csv", index=False)
print(f"Saved data/sales_raw.csv with {len(df)} rows")
