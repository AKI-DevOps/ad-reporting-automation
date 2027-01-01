import csv

# Sample campaign data: in real use, this comes from 【entity-Meta¦canonical_name=Meta】/Google Ads export
campaigns = [
    {"campaign": "【entity-Meta¦canonical_name=Meta】 - Prospecting", "spend": 20000, "revenue": 60000, "orders": 40, "impressions": 50000, "clicks": 1000},
    {"campaign": "【entity-Meta¦canonical_name=Meta】 - Retargeting", "spend": 8000, "revenue": 36000, "orders": 30, "impressions": 15000, "clicks": 600},
    {"campaign": "Google - Search", "spend": 12000, "revenue": 30000, "orders": 20, "impressions": 8000, "clicks": 400},
]

CAC_LIMIT = 600  # alert if customer acquisition cost crosses this

rows = []
for c in campaigns:
    roas = c["revenue"] / c["spend"]
    cac = c["spend"] / c["orders"]
    ctr = c["clicks"] / c["impressions"] * 100
    cpc = c["spend"] / c["clicks"]
    alert = "ALERT: CAC high" if cac > CAC_LIMIT else "OK"

    rows.append({
        "campaign": c["campaign"],
        "spend": c["spend"],
        "revenue": c["revenue"],
        "orders": c["orders"],
        "roas": round(roas, 2),
        "cac": round(cac),
        "ctr_percent": round(ctr, 2),
        "cpc": round(cpc, 2),
        "status": alert,
    })
    print(c["campaign"], "| ROAS", round(roas, 2), "| CAC", round(cac), "|", alert)

with open("daily_report.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Report saved: daily_report.csv")
