"""Generate SYNTHETIC retail data for the fictional GrandOak Market (educational use only)."""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)  # fixed seed = same data every run

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
(ROOT / "docs").mkdir(exist_ok=True)

# ---------- Product catalogue (JSON) ----------
items = {
    "Groceries": [("White Maize Meal 5kg", 64.99), ("Long Grain Rice 2kg", 42.99),
                  ("Sunflower Oil 2L", 69.99), ("Brown Bread 700g", 17.99),
                  ("Rooibos Tea 80s", 34.99), ("Peanut Butter 400g", 39.99)],
    "Beverages": [("Orange Juice 1L", 24.99), ("Still Water 1.5L", 12.99),
                  ("Cola 2L", 23.99), ("Instant Coffee 200g", 89.99)],
    "Household": [("Washing Powder 2kg", 84.99), ("Dishwashing Liquid 750ml", 29.99),
                  ("Toilet Paper 9s", 74.99), ("Bleach 750ml", 19.99)],
    "Personal Care": [("Bath Soap 4 Pack", 36.99), ("Toothpaste 100ml", 22.99),
                      ("Body Lotion 400ml", 54.99), ("Shampoo 400ml", 49.99)],
    "Electronics": [("AA Batteries 8 Pack", 79.99), ("LED Bulb 9W", 34.99),
                    ("USB Cable", 59.99), ("Earphones", 99.99)],
}
suppliers = ["Ubuntu Wholesale", "Protea Distributors", "Highveld Supply Co", "Cape Trade Partners"]
products = []
n = 1
for category, rows in items.items():
    for name, price in rows:
        products.append({"Product_ID": f"P{n:03d}", "Product Name": name, "Category": category,
                         "Unit Price": price, "Supplier": str(rng.choice(suppliers))})
        n += 1
catalog = pd.DataFrame(products)
prices = dict(zip(catalog["Product_ID"], catalog["Unit Price"]))

# Controlled problems in the catalogue
catalog.loc[[1, 7], "Category"] = catalog.loc[[1, 7], "Category"].str.upper()
catalog.loc[[11, 15], "Category"] = "  " + catalog.loc[[11, 15], "Category"].str.lower()
catalog.loc[[4, 18], "Supplier"] = None
catalog = pd.concat([catalog, catalog.iloc[[2]]], ignore_index=True)  # 1 duplicate
catalog.to_json(RAW / "product_catalog.json", orient="records", indent=2)

# ---------- Branch directory (Excel) ----------
branches = pd.DataFrame(
    [["B01", "GrandOak Sandton", "Johannesburg", "Gauteng", "Thandi Mokoena"],
     ["B02", "GrandOak Soweto", "Johannesburg ", "GP", "Sipho Dlamini"],
     ["B03", "GrandOak Menlyn", "Pretoria", "gauteng", "Anele Nkosi"],
     ["B04", "GrandOak Umhlanga", "Durban", "KwaZulu-Natal", "Priya Naidoo"],
     ["B05", "GrandOak Claremont", "cape town", "Western Cape", "Liam Jacobs"],
     ["B06", "GrandOak Gqeberha", "Gqeberha", "Eastern Cape", None],
     ["B07", "GrandOak Polokwane", "Polokwane", "Limpopo", "Lerato Maleka"],
     ["B08", "GrandOak Bloemfontein", "Bloemfontein", "Free State ", "Johan Botha"]],
    columns=["Branch ID", "Branch Name", "City", "Province", "Branch Manager"])
branches.to_excel(RAW / "branch_directory.xlsx", index=False, sheet_name="Branches")

# ---------- Sales transactions (CSV) ----------
N = 600
product_ids = rng.choice(list(prices), N)
quantity = rng.integers(1, 9, N)
unit_price = np.array([prices[p] for p in product_ids])
dates = pd.Timestamp("2026-01-01") + pd.to_timedelta(rng.integers(0, 273, N), unit="D")

sales = pd.DataFrame({
    "Transaction ID": [f"T{i:05d}" for i in range(1, N + 1)],
    "Transaction Date": dates.strftime("%Y-%m-%d"),
    "Customer ID": [f"C{i:04d}" for i in rng.integers(1, 251, N)],
    "Product ID": product_ids,
    "Branch ID": rng.choice(branches["Branch ID"], N),
    "Quantity": pd.array(quantity, dtype="Int64"),
    "Unit Price": unit_price,
    "Total Sales Amount": np.round(quantity * unit_price, 2),
    "Payment Method": rng.choice(["Card", "Cash", "EFT", "Mobile Wallet"], N, p=[.55, .25, .1, .1]),
})

def pick(count):
    return rng.choice(N, count, replace=False)

# Controlled problems in sales
i = pick(60); sales.loc[i, "Transaction Date"] = dates[i].strftime("%d/%m/%Y")
i = pick(30); sales.loc[i, "Payment Method"] = sales.loc[i, "Payment Method"].str.upper()
i = pick(30); sales.loc[i, "Payment Method"] = " " + sales.loc[i, "Payment Method"].str.lower()
i = pick(20); sales.loc[i, "Product ID"] = sales.loc[i, "Product ID"].str.lower()
i = pick(20); sales.loc[i, "Branch ID"] = sales.loc[i, "Branch ID"] + " "

bad = pick(40)
sales.loc[bad[:8], "Quantity"] *= -1                 # negative quantity
sales.loc[bad[8:12], "Quantity"] = 0                 # zero quantity
sales.loc[bad[12:27], "Total Sales Amount"] *= 10    # inaccurate totals
sales.loc[bad[27:], "Quantity"] = pd.NA              # missing quantity

sales["Unit Price"] = sales["Unit Price"].astype(object)
i = pick(25); sales.loc[i, "Unit Price"] = ["R " + f"{v:.2f}" for v in sales.loc[i, "Unit Price"]]
sales.loc[pick(12), "Unit Price"] = None
sales.loc[pick(18), "Customer ID"] = None
sales.loc[pick(20), "Payment Method"] = None

dupes = sales.iloc[pick(25)]
sales = pd.concat([sales, dupes], ignore_index=True).sample(frac=1, random_state=42)
sales.to_csv(RAW / "sales_transactions_raw.csv", index=False)

# ---------- Record of how the data was made ----------
(ROOT / "docs" / "data_generation_log.md").write_text(f"""# Data generation log
All data is SYNTHETIC, created with NumPy and pandas (random seed 42) for educational purposes.
It does not describe any real company.

## Files
- sales_transactions_raw.csv: {len(sales)} rows ({N} transactions + 25 duplicates)
- product_catalog.json: {len(catalog)} rows (22 products + 1 duplicate)
- branch_directory.xlsx: {len(branches)} branches

## Intentionally introduced issues
- Sales: 25 duplicate rows; 60 dates as DD/MM/YYYY; mixed case/spaces in Payment Method;
  lower-case Product IDs and trailing spaces in Branch IDs (20 each).
- Sales: 8 negative, 4 zero and 13 missing quantities; 15 totals multiplied by 10.
- Sales: 25 prices stored as text ("R 12.99"); 12 missing prices, 18 missing customer IDs,
  20 missing payment methods (random picks may overlap).
- Products: inconsistent category case/spaces, 2 missing suppliers, 1 duplicate.
- Branches: inconsistent province/city spelling, case and spaces; 1 missing manager.
""", encoding="utf-8")

print("Sales:", sales.shape)
print("Products:", catalog.shape)
print("Branches:", branches.shape)
