# try_outliers.py  (quick manual check, not part of the app)
import pandas as pd

from modules.data_loader import load_dataset
from modules.outlier_detector import (
    column_outlier_report,
    detect_isolation_forest,
    get_outlier_rows,
)

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 20)

df = load_dataset("sample_data/messy_customers.csv")

print("OUTLIER REPORT")
print(column_outlier_report(df))

print("\nSALARY OUTLIERS (IQR)")
print(get_outlier_rows(df, "salary", "iqr")[["Original Index", "customer_id", "salary"]])

print("\nISOLATION FOREST (top rows)")
forest = detect_isolation_forest(df)
print(forest[["Original Index", "Anomaly Score", "Most Unusual Column", "age", "salary"]].head(10))