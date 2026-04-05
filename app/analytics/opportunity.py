import pandas as pd

def find_opportunities(df: pd.DataFrame, threshold=0.15):
    df = df.copy()
    df["price_per_m2"] = df["price"] / df["area_m2"].replace(0, 1)

    grouped = (
        df.groupby(["neighborhood", "property_type"])["price_per_m2"]
        .mean()
        .reset_index()
        .rename(columns={"price_per_m2": "expected_price_m2"})
    )

    merged = df.merge(grouped, on=["neighborhood", "property_type"], how="left")
    merged["expected_price"] = merged["expected_price_m2"] * merged["area_m2"]
    merged["discount_pct"] = 1 - (merged["price"] / merged["expected_price"])

    opps = merged[merged["discount_pct"] >= threshold].sort_values("discount_pct", ascending=False)
    return opps