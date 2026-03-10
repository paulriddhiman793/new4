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
print("NUMERIC_COLS:", list(df.select_dtypes(include=[np.number]).columns))
target_col, confidence, reason, _ = infer_target_column(df, verbose=False)
print("INFERRED_TARGET_COL:", target_col)
print("TARGET_CONFIDENCE:", confidence)
print("TARGET_REASON:", reason)
y_raw = df[target_col]

if y_raw.nunique(dropna=True) <= 20:
    task_type = "classification"
    model = RandomForestClassifier(n_estimators=90, random_state=42)
else:
    task_type = "regression"
    model = RandomForestRegressor(n_estimators=110, random_state=42)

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

print("BUSINESS_SIGNAL_TOP5_MEANS:")
num_means = df.select_dtypes(include=[np.number]).mean(numeric_only=True)
for col in list(num_means.index)[:5]:
    print(f"  {col}={float(num_means[col]):.3f}")
