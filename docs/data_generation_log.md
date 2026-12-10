# Data generation log
All data is SYNTHETIC, created with NumPy and pandas (random seed 42) for educational purposes.
It does not describe any real company.

## Files
- sales_transactions_raw.csv: 625 rows (600 transactions + 25 duplicates)
- product_catalog.json: 23 rows (22 products + 1 duplicate)
- branch_directory.xlsx: 8 branches

## Intentionally introduced issues
- Sales: 25 duplicate rows; 60 dates as DD/MM/YYYY; mixed case/spaces in Payment Method;
  lower-case Product IDs and trailing spaces in Branch IDs (20 each).
- Sales: 8 negative, 4 zero and 13 missing quantities; 15 totals multiplied by 10.
- Sales: 25 prices stored as text ("R 12.99"); 12 missing prices, 18 missing customer IDs,
  20 missing payment methods (random picks may overlap).
- Products: inconsistent category case/spaces, 2 missing suppliers, 1 duplicate.
- Branches: inconsistent province/city spelling, case and spaces; 1 missing manager.
