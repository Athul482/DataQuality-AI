# try_validator.py  (quick manual check, not part of the app)
import pandas as pd

from modules.data_loader import load_dataset
from modules.data_validator import category_group_table, validate_dataset

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 20)
pd.set_option("display.max_colwidth", 70)

df = load_dataset("sample_data/messy_customers.csv")

# A custom rule to try: city must be one of four known values
rules = [{
    "name": "City must be a known city",
    "column": "city",
    "type": "allowed_values",
    "values": ["Kochi", "Mumbai", "Delhi", "Chennai"],
}]

result = validate_dataset(df, custom_rules=rules)

print("COLUMNS CHECKED")
for check, cols in result["checked_columns"].items():
    print(f"  {check}: {cols}")

print("\nSUMMARY")
print(result["summary"])

print("\nALL ISSUES")
print(result["issues"][["Row Index", "Column", "Value", "Issue Type", "Dimension"]])

print("\nCATEGORY CLEANUP PLAN")
print(category_group_table(df))

print("\nVALIDITY   :", result["validity"])
print("CONSISTENCY:", result["consistency"])
print("RULE ERRORS:", result["rule_errors"])