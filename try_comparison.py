# try_comparison.py  (quick manual check, not part of the app)
import pandas as pd

from modules.comparison import compare_datasets
from modules.data_cleaner import clean_dataset
from modules.data_loader import load_dataset

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 20)

df = load_dataset("sample_data/messy_customers.csv")

plan = {
    "standardize_categories": True,
    "convert_types": True,
    "outliers": [{"column": "salary", "method": "zscore", "action": "cap"}],
    "remove_duplicates": True,
    "fill_numeric": {"strategy": "median"},
    "fill_categorical": True,
}
cleaned, log = clean_dataset(df, plan)
result = compare_datasets(df, cleaned)

print("MAIN METRICS")
print(result["metrics"])
print("\nQUALITY DIMENSIONS")
print(result["dimensions"])
print("\nMISSING BY COLUMN")
print(result["missing_by_column"])
print("\nDATA TYPE CHANGES")
print(result["dtype_changes"])
print(f"\nBEFORE: {result['score_before']['overall']} ({result['score_before']['grade']})")
print(f"AFTER : {result['score_after']['overall']} ({result['score_after']['grade']})")