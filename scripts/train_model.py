from app.services import load_properties_df
from app.ml.train import train_models

if __name__ == "__main__":
    df = load_properties_df()
    results, best = train_models(df)
    print(results)
    print(f"Melhor modelo: {best}")