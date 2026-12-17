# try_cleaner.py  (quick manual check, not part of the app)
import pandas as pd

from modules.data_cleaner import clean_dataset
from modules.data_loader import load_dataset
from modules.quality_score import calculate_quality_score

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 20)
pd.set_option("display.max_colwidth", 90)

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

print(log)
print(f"\nRows            : {len(df)} -> {len(cleaned)}")
print(f"Missing cells   : {int(df.isna().sum().sum())} -> {int(cleaned.isna().sum().sum())}")
print(f"Duplicate rows  : {int(df.duplicated().sum())} -> {int(cleaned.duplicated().sum())}")
print(f"Quality score   : {calculate_quality_score(df)['overall']} -> "
      f"{calculate_quality_score(cleaned)['overall']}")
print(f"\nOriginal still has {len(df)} rows and {int(df.isna().sum().sum())} missing cells (untouched).")