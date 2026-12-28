"""Retail sales analysis: clean the raw data, answer business questions, save charts."""
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------- 1. Load ----------
df = pd.read_csv("data/sales_raw.csv", parse_dates=["date"])
print("Raw rows:", len(df))

# ---------- 2. Clean ----------
df = df.drop_duplicates()
df["branch"] = df["branch"].str.strip().str.title()
df["payment_method"] = df["payment_method"].fillna("Unknown")
df = df[df["quantity"] > 0]  # remove invalid quantities
print("Clean rows:", len(df))

# ---------- 3. Feature engineering ----------
df["revenue"] = df["quantity"] * df["unit_price"] * (1 - df["discount"])
df["month"] = df["date"].dt.to_period("M").astype(str)

# ---------- 4. Business questions ----------
total = df["revenue"].sum()
print(f"\nTotal revenue: Rs. {total:,.0f}")
print(f"Average order value: Rs. {df['revenue'].mean():,.0f}")

by_cat = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
by_branch = df.groupby("branch")["revenue"].sum().sort_values(ascending=False)
by_month = df.groupby("month")["revenue"].sum()
by_pay = df["payment_method"].value_counts()
top_products = df.groupby("product")["revenue"].sum().nlargest(5)

print("\nRevenue by category:\n", by_cat.round(0))
print("\nTop 5 products:\n", top_products.round(0))
print("\nRevenue by branch:\n", by_branch.round(0))
print("\nPayment methods (orders):\n", by_pay)

# ---------- 5. Charts ----------
fig, ax = plt.subplots(2, 2, figsize=(12, 8))
by_cat.plot.bar(ax=ax[0, 0], color="#2a6f97", title="Revenue by category")
top_products.plot.barh(ax=ax[0, 1], color="#468faf", title="Top 5 products")
by_month.plot(ax=ax[1, 0], marker="o", color="#014f86", title="Monthly revenue")
by_pay.plot.pie(ax=ax[1, 1], autopct="%1.0f%%", title="Payment methods", ylabel="")
for a in ax.flat[:3]:
    a.set_xlabel("")
    a.set_ylabel("Rs.")
plt.tight_layout()
plt.savefig("charts/summary.png", dpi=150)
print("\nSaved charts/summary.png")

df.to_csv("data/sales_clean.csv", index=False)
