import pandas as pd

def clean_properties(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["neighborhood"] = df["neighborhood"].astype(str).str.strip().str.title()
    df["property_type"] = df["property_type"].astype(str).str.strip().str.title()
    df["city"] = df["city"].astype(str).str.strip().str.title()
    df["state"] = df["state"].astype(str).str.strip().str.upper()

    numeric_cols = ["price", "area_m2", "bedrooms", "bathrooms", "parking_spaces", "latitude", "longitude"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["price", "area_m2", "neighborhood", "property_type"])
    return df