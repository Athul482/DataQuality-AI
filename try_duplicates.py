# try_duplicates.py  (quick manual check, not part of the app)
import pandas as pd

from modules.data_loader import load_dataset
from modules.duplicate_detector import duplicate_summary, find_duplicates

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 20)

df = load_dataset("sample_data/messy_customers.csv")

print("SUMMARY")
for key, value in duplicate_summary(df).items():
    print(f"  {key}: {value}")

print("\nDUPLICATE ROWS")
print(find_duplicates(df)[["Original Index", "Group ID", "customer_id", "name", "Is Extra Copy"]])

