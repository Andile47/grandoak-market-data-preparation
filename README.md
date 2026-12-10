# GrandOak Market: Data Preparation and Integration

CAPACITI DEMAND 2, Practical Project 1: Python Data Preparation and Data Sources.

> All data is **synthetic**, created for educational purposes. Findings do not describe a real business.

## What it does
Combines CSV, JSON and Excel retail data, cleans and validates it with Python, and calculates five KPIs. 625 raw sales rows become 600 clean transactions.

## Structure
- `data/raw/`: original datasets
- `data/processed/grandoak_sales_cleaned.csv`: cleaned dataset
- `notebooks/grandoak_market_data_preparation.ipynb`: code and outputs
- `docs/`: business problem, data sources, methodology, KPI dictionary, generation log
- `scripts/generate_datasets.py`: data generator
- `evidence/`: execution screenshots

## How to run (Windows)
```
py -3.14 -m pip install -r requirements.txt
py -3.14 scripts\generate_datasets.py
```
Then open the notebook in VS Code and choose **Run All**.

## Key results
| KPI | Result |
|---|---|
| Total Revenue | R 139,652.47 |
| Total Transactions | 600 |
| Total Customers | 217 |
| Average Transaction Value | R 232.75 |
| Units Sold | 2,753 |

## Author
Andile Khoza
