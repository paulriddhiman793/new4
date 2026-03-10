import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from model_transparency import run_pipeline
from model_transparency import run_pipeline_from_df, infer_target_column

# Required by workflow:
from model_transparency import run_pipeline

df = pd.read_csv(r"D:\\Downloads\\analyse5_20260311_025354\\shared\\datasets\\Housing.csv")
print("DATASET_PATH:", r"D:\\Downloads\\analyse5_20260311_025354\\shared\\datasets\\Housing.csv")
print("DATASET_SHAPE:", df.shape)
print("COLUMNS:", list(df.columns))

target_col, confidence, reason, _ = infer_target_column(df, verbose=False)
print("INFERRED_TARGET_COL:", target_col)
print("TARGET_CONFIDENCE:", confidence)
print("TARGET_REASON:", reason)
y_raw = df[target_col]
if y_raw.nunique(dropna=True) <= 20:
    task_type = "classification"
    model = RandomForestClassifier(n_estimators=100, random_state=42)
else:
    task_type = "regression"
    model = RandomForestRegressor(n_estimators=120, random_state=42)

print("TARGET_COL:", target_col)
print("TASK_TYPE:", task_type)
run_pipeline_from_df(
    model=model,
    df=df,
    target_col=target_col,
    task_type=task_type,
    test_size=0.2,
    scale=(task_type == "regression"),
    cv=3,
    n_walkthrough=2
)

print("NULL_RATE_TOP5:")
null_rate = (df.isna().mean().sort_values(ascending=False).head(5) * 100).round(2)
for k, v in null_rate.items():
    print(f"  {k}: {v}%")
