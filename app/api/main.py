from fastapi import FastAPI
from sqlalchemy import create_engine
import pandas as pd
from app.config import settings
from app.ml.predict import predict_price
from app.analytics.opportunity import find_opportunities

app = FastAPI(title="Hortolândia Real Estate AI API")

def load_df():
    engine = create_engine(settings.DATABASE_URL)
    return pd.read_sql("SELECT * FROM properties", engine)

@app.get("/")
def root():
    return {"message": "API do mercado imobiliário de Hortolândia"}

@app.get("/properties")
def get_properties(limit: int = 50):
    df = load_df()
    return df.head(limit).to_dict(orient="records")

@app.get("/stats/by-neighborhood")
def stats_by_neighborhood():
    df = load_df()
    df["price_per_m2"] = df["price"] / df["area_m2"]
    result = (
        df.groupby("neighborhood")
        .agg(avg_price=("price", "mean"), avg_price_m2=("price_per_m2", "mean"), listings=("id", "count"))
        .reset_index()
    )
    return result.to_dict(orient="records")

@app.get("/stats/opportunities")
def opportunities():
    df = load_df()
    opps = find_opportunities(df)
    return opps.head(20).to_dict(orient="records")

@app.post("/predict")
def predict(payload: dict):
    predicted = predict_price(payload)
    return {"predicted_price": round(predicted, 2)}