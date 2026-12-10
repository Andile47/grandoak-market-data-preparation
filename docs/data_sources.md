# Data sources and collection

All files in this project are synthetic and were generated for educational purposes with `scripts/generate_datasets.py` (random seed 42).

## Data sources identified

| Source | What it provides | Format | Used here |
|---|---|---|---|
| Point-of-sale system | Sales transactions | CSV | Yes: `sales_transactions_raw.csv` |
| Product management system | Names, categories, prices, suppliers | JSON | Yes: `product_catalog.json` |
| Head office branch records | Branch names, locations, managers | Excel | Yes: `branch_directory.xlsx` |
| Customer loyalty (CRM) database | Customer profiles and purchase history | SQL database | No |
| Inventory management system | Stock levels and reorders | SQL database | No |
| Supplier API | Costs and delivery information | JSON | No |
| Online store | Web orders and returns | CSV or API | No |

## Collection
The sales file has 625 raw rows (600 unique transactions and 25 duplicates), the catalogue 23 rows and the branch directory 8 rows. The deliberate quality issues are listed in `data_generation_log.md`.
