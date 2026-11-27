import os
import pymysql
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("images", exist_ok=True)

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="portfolio_finance"
)

query = """
SELECT 
    CASE 
        WHEN (balance / NULLIF(credit_limit, 0)) > 1.00 THEN 'Over-Limit (>100%)'
        WHEN (balance / NULLIF(credit_limit, 0)) >= 0.75 AND prcfullpayment < 0.10 THEN 'Near-Maxed (75-100%)'
        WHEN cash_advance > purchases AND cash_advance > 0 THEN 'Cash-Advance Dep.'
        WHEN prcfullpayment >= 0.75 AND purchases > 0 THEN 'Prime Transactors'
        WHEN balance > 0 AND prcfullpayment < 0.75 THEN 'Healthy Revolvers'
        ELSE 'Dormant'
    END AS segment,
    COUNT(*) AS accounts,
    SUM(balance) / 1e6 AS balance_m,
    SUM(purchases) / 1e6 AS purchases_m,
    SUM(cash_advance) / 1e6 AS cash_advance_m
FROM credit_transactions
GROUP BY segment
ORDER BY balance_m ASC;
"""

df = pd.read_sql(query, conn)
conn.close()

plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#333333"
plt.rcParams["axes.linewidth"] = 0.8

# Chart 1: Outstanding Debt Exposure by Customer Segment
fig, ax = plt.subplots(figsize=(10, 5.5), facecolor="#121212")
ax.set_facecolor("#121212")

colors = ["#555555", "#C5A059", "#D4AF37", "#B87333", "#E07A5F", "#D94E4E"]
bars = ax.barh(df["segment"], df["balance_m"], color=colors, height=0.6)

ax.set_title("Outstanding Debt Exposure by Customer Segment ($ Millions)", color="#F5F5F0", fontsize=14, fontweight="bold", pad=16)
ax.set_xlabel("Total Unpaid Balance ($M)", color="#CCCCCC", fontsize=11)
ax.tick_params(colors="#E5E5E5", labelsize=10)
ax.xaxis.grid(True, linestyle="--", alpha=0.2, color="#888888")
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

for bar, (_, row) in zip(bars, df.iterrows()):
    ax.text(
        bar.get_width() + 0.12,
        bar.get_y() + bar.get_height() / 2,
        f"${row['balance_m']:.2f}M ({int(row['accounts']):,} accts)",
        va="center",
        color="#F5F5F0",
        fontsize=9.5,
        fontweight="bold"
    )

ax.set_xlim(0, df["balance_m"].max() * 1.32)
plt.tight_layout()
plt.savefig("images/debt_exposure_by_segment.png", dpi=300, facecolor="#121212")
plt.close()

# Chart 2: Retail Purchases vs. Cash Advances ($M)
df_sorted = df.sort_values("purchases_m", ascending=True)
y = range(len(df_sorted))
height = 0.36

fig, ax = plt.subplots(figsize=(10, 5.5), facecolor="#121212")
ax.set_facecolor("#121212")

ax.barh([i + height/2 for i in y], df_sorted["purchases_m"], height=height, label="Retail Purchases ($M)", color="#D4AF37")
ax.barh([i - height/2 for i in y], df_sorted["cash_advance_m"], height=height, label="Cash Advances ($M)", color="#D94E4E")

ax.set_yticks(list(y))
ax.set_yticklabels(df_sorted["segment"], color="#E5E5E5", fontsize=10)
ax.set_title("Spending Behavior: Retail Purchases vs. Cash Advances ($ Millions)", color="#F5F5F0", fontsize=14, fontweight="bold", pad=16)
ax.set_xlabel("Volume ($M)", color="#CCCCCC", fontsize=11)
ax.tick_params(colors="#E5E5E5", labelsize=10)
ax.xaxis.grid(True, linestyle="--", alpha=0.2, color="#888888")
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(facecolor="#1E1E1E", edgecolor="#333333", labelcolor="#F5F5F0", fontsize=10, loc="lower right")

plt.tight_layout()
plt.savefig("images/purchases_vs_cash_advances.png", dpi=300, facecolor="#121212")
plt.close()

print("Charts saved successfully to images/ folder.")