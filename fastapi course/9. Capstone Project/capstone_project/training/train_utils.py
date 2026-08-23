import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor

FEATURES = [
    "year","mileage","engine_size","horsepower","owners","age",
    "brand","model","fuel_type","transmission","body_type","city",
    "condition","color","seller_type","service_history"
]
TARGET = "price"

def build_pipeline(df):
    categorical = df[FEATURES].select_dtypes(include=["object"]).columns.tolist()
    numerical = [c for c in FEATURES if c not in categorical]

    num_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median"))
    ])
    cat_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore"))
    ])
    preprocessor = ColumnTransformer([
        ("num", num_pipe, numerical),
        ("cat", cat_pipe, categorical)
    ])
    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", RandomForestRegressor(n_estimators=300, random_state=42, n_jobs=-1))
    ])
