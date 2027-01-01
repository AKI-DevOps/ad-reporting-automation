# Ad Reporting Automation

Python script that generates a daily performance report for Meta and Google Ads campaigns.

## What it calculates
- ROAS = Revenue / Ad Spend
- CAC = Ad Spend / Orders
- CTR = Clicks / Impressions x 100
- CPC = Ad Spend / Clicks

## Alert logic
Flags `ALERT: CAC high` when CAC crosses the configured limit (default: Rs. 600), so budget is not wasted on unprofitable campaigns.

## How to run
```bash
python3 report.py
