from pathlib import Path
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from train_utils import FEATURES, TARGET, build_pipeline

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "cars.csv"
MODEL_PATH = Path(__file__).resolve().parent.parent / "model.joblib"

df = pd.read_csv(DATA_PATH)
missing = [c for c in FEATURES + [TARGET] if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns in dataset: {missing}")

X = df[FEATURES]
y = df[TARGET]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = build_pipeline(df)
model.fit(X_train, y_train)
pred = model.predict(X_test)

print(f"MAE: {mean_absolute_error(y_test, pred):.2f}")
print(f"R2: {r2_score(y_test, pred):.4f}")

joblib.dump(model, MODEL_PATH)
print(f"Saved model to {MODEL_PATH}")
