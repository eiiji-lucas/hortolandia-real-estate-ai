import pandas as pd

def add_price_per_m2(df: pd.DataFrame):
    df = df.copy()
    df["price_per_m2"] = df["price"] / df["area_m2"].replace(0, 1)
    return df

def market_summary(df: pd.DataFrame):
    df = add_price_per_m2(df)
    return {
        "avg_price": round(df["price"].mean(), 2),
        "median_price": round(df["price"].median(), 2),
        "avg_price_m2": round(df["price_per_m2"].mean(), 2),
        "total_listings": int(len(df)),
    }

def neighborhood_stats(df: pd.DataFrame):
    df = add_price_per_m2(df)
    return (
        df.groupby("neighborhood")
        .agg(
            avg_price=("price", "mean"),
            median_price=("price", "median"),
            avg_price_m2=("price_per_m2", "mean"),
            listings=("id", "count"),
        )
        .reset_index()
        .sort_values("avg_price_m2", ascending=False)
    )