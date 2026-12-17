# try_score.py  (quick manual check, not part of the app)
import pandas as pd

from modules.data_loader import load_dataset
from modules.quality_score import calculate_quality_score, score_table

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 20)
pd.set_option("display.max_colwidth", 80)

df = load_dataset("sample_data/messy_customers.csv")
result = calculate_quality_score(df)

print(score_table(result))
print(f"\nOVERALL: {result['overall']} / 100  ({result['grade']})")