# Customer Segmentation with K-Means (Python, scikit-learn)

Groups customers into segments based on how recently they bought (Recency), how often (Frequency) and how much they spent (Monetary). This is called RFM analysis, a common technique in retail and marketing analytics.

> **Note:** The data is **synthetic**, generated inside the script. It is not real customer data.

![Customer segments](segments.png)

## What it does
1. Creates 500 synthetic customers with Recency, Frequency and Monetary values.
2. Scales the features so they are comparable.
3. Tries k = 2 to 6 clusters and picks the best using the silhouette score (k = 3, score 0.70).
4. Profiles each cluster and names the segments: **Loyal**, **Occasional**, **Lapsed**.
5. Saves a scatter plot and a CSV of customers with their segment.

## Result (synthetic data)
| Segment | Customers | Avg purchases | Avg spend (Rs.) |
|---|---|---|---|
| Loyal | 150 | 20 | 44,608 |
| Occasional | 205 | 7 | 11,996 |
| Lapsed | 145 | 2 | 2,959 |

A business could reward Loyal customers, send offers to Occasional ones, and run win-back campaigns for Lapsed ones.

## Run it
```bash
pip install -r requirements.txt
python segmentation.py
```

## Skills shown
Unsupervised machine learning (K-Means), feature scaling, model evaluation (silhouette score), data visualisation, turning results into business actions.
