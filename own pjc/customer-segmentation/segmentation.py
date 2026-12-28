"""Customer segmentation with RFM features and K-Means clustering.

RFM = Recency (days since last purchase), Frequency (number of purchases),
Monetary (total spend). Customers with similar RFM values are grouped together.
The data is synthetic and generated inside this script.
"""
import numpy as np # pyright: ignore[reportMissingImports]
import pandas as pd # pyright: ignore[reportMissingModuleSource]
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(7)

# ---------- 1. Synthetic customers from 3 hidden behaviour types ----------
def group(n, rec, freq, mon):
    return pd.DataFrame({
        "recency": rng.normal(*rec, n).clip(1, 365),
        "frequency": rng.normal(*freq, n).clip(1, None),
        "monetary": rng.normal(*mon, n).clip(200, None),
    })

df = pd.concat([
    group(150, (15, 8), (20, 4), (45000, 8000)),   # loyal big spenders
    group(200, (60, 20), (7, 2), (12000, 3000)),   # occasional
    group(150, (200, 40), (2, 1), (3000, 1200)),   # lapsed
], ignore_index=True).round(0)
df.insert(0, "customer_id", range(1, len(df) + 1))

# ---------- 2. Scale features ----------
X = StandardScaler().fit_transform(df[["recency", "frequency", "monetary"]])

# ---------- 3. Choose k using the silhouette score ----------
print("k  silhouette")
scores = {}
for k in range(2, 7):
    labels = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(X)
    scores[k] = silhouette_score(X, labels)
    print(f"{k}  {scores[k]:.3f}")
best_k = max(scores, key=scores.get)
print(f"\nBest k = {best_k}")

# ---------- 4. Final model and profile ----------
df["cluster"] = KMeans(n_clusters=best_k, n_init=10, random_state=0).fit_predict(X)
profile = df.groupby("cluster")[["recency", "frequency", "monetary"]].mean().round(0)
profile["customers"] = df["cluster"].value_counts().sort_index()
print("\nCluster profile (averages):\n", profile)

# Name segments from simple rules on the averages
def name_segment(r):
    if r["recency"] < 40 and r["frequency"] > 12:
        return "Loyal"
    if r["recency"] > 120:
        return "Lapsed"
    return "Occasional"

df["segment"] = df["cluster"].map(profile.apply(name_segment, axis=1))
print("\nSegment sizes:\n", df["segment"].value_counts())

# ---------- 5. Chart ----------
colors = {"Loyal": "#2a9d8f", "Occasional": "#e9c46a", "Lapsed": "#e76f51"}
fig, ax = plt.subplots(figsize=(8, 6))
for seg, g in df.groupby("segment"):
    ax.scatter(g["frequency"], g["monetary"], s=18, alpha=.7, label=seg, color=colors.get(seg))
ax.set_xlabel("Purchases (frequency)")
ax.set_ylabel("Total spend (Rs.)")
ax.set_title("Customer segments (K-Means on RFM)")
ax.legend()
plt.tight_layout()
plt.savefig("segments.png", dpi=150)
df.to_csv("customers_segmented.csv", index=False)
print("\nSaved segments.png and customers_segmented.csv")

import pandas
print(pandas.__file__)
