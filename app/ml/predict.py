import joblib
import pandas as pd

def predict_price(data: dict, model_path="data/models/best_model.pkl"):
    model = joblib.load(model_path)
    df = pd.DataFrame([data])
    prediction = model.predict(df)[0]
    return float(prediction)