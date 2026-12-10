# Methodology note

**Collection:** Three synthetic datasets were generated with NumPy and pandas using a fixed random seed: sales transactions (CSV), a product catalogue (JSON) and a branch directory (Excel). Controlled quality problems were added so that cleaning could be demonstrated.

**Exploration:** Pandas was used to view the first and last records, check rows, columns, data types and summary statistics, and count missing values and duplicates.

**Cleaning:** Column names, identifiers, categories, provinces and payment methods were standardised, and duplicate records were removed. Missing payment methods, customer IDs, suppliers and managers were labelled rather than invented.

**Transformation:** Two date formats were converted to one date type, and text prices became numbers. Missing prices were filled from the catalogue. Missing, zero or negative quantities were recovered by dividing the recorded total by the unit price, assuming those totals were correct. Total_Sales was recalculated as quantity multiplied by unit price, which corrected inaccurate totals. The three datasets were joined on product and branch IDs.

**Validation:** Checks confirmed unchanged row counts after merging, unique transaction IDs, no missing values, and valid quantities and prices. The result, 600 records, was exported to CSV.
