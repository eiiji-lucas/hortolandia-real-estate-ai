import folium
import pandas as pd

def generate_map(df: pd.DataFrame, output_path="data/maps/hortolandia_map.html"):
    df = df.dropna(subset=["latitude", "longitude"]).copy()

    center = [df["latitude"].mean(), df["longitude"].mean()]
    m = folium.Map(location=center, zoom_start=12)

    for _, row in df.iterrows():
        popup = (
            f"{row['title']}<br>"
            f"Bairro: {row['neighborhood']}<br>"
            f"Preço: R$ {row['price']:,.0f}<br>"
            f"Área: {row['area_m2']} m²"
        )

        folium.CircleMarker(
            location=[row["latitude"], row["longitude"]],
            radius=6,
            popup=popup,
            fill=True
        ).add_to(m)

    m.save(output_path)
    return output_path