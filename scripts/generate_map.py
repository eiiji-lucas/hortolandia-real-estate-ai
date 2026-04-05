from app.services import load_properties_df
from app.analytics.geo_analysis import generate_map

if __name__ == "__main__":
    df = load_properties_df()
    path = generate_map(df)
    print(f"Mapa salvo em: {path}")