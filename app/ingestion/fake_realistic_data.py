import random
import pandas as pd

HORTOLANDIA_NEIGHBORHOODS = {
    "Jardim Amanda": {"price_m2": 4200, "lat": -22.864, "lon": -47.215},
    "Rosolém": {"price_m2": 5200, "lat": -22.850, "lon": -47.220},
    "Nova Hortolândia": {"price_m2": 4700, "lat": -22.856, "lon": -47.210},
    "Jardim Boa Vista": {"price_m2": 5400, "lat": -22.846, "lon": -47.225},
    "Jardim São Bento": {"price_m2": 4900, "lat": -22.842, "lon": -47.205},
    "Centro": {"price_m2": 6500, "lat": -22.858, "lon": -47.220},
    "Parque Ortolândia": {"price_m2": 6100, "lat": -22.855, "lon": -47.218},
    "Vila Real": {"price_m2": 4600, "lat": -22.861, "lon": -47.212},
}

PROPERTY_TYPES = ["Casa", "Apartamento", "Terreno"]

def generate_hortolandia_properties(n=500):
    rows = []

    for i in range(n):
        neighborhood = random.choice(list(HORTOLANDIA_NEIGHBORHOODS.keys()))
        property_type = random.choice(PROPERTY_TYPES)

        area = random.randint(40, 260) if property_type != "Terreno" else random.randint(125, 500)
        bedrooms = random.randint(1, 5) if property_type != "Terreno" else 0
        bathrooms = random.randint(1, 4) if property_type != "Terreno" else 0
        parking = random.randint(0, 3) if property_type != "Terreno" else 0

        base_price_m2 = HORTOLANDIA_NEIGHBORHOODS[neighborhood]["price_m2"]

        type_multiplier = {
            "Casa": 1.08,
            "Apartamento": 1.00,
            "Terreno": 0.72
        }[property_type]

        noise = random.uniform(0.85, 1.18)
        price = area * base_price_m2 * type_multiplier * noise

        lat = HORTOLANDIA_NEIGHBORHOODS[neighborhood]["lat"] + random.uniform(-0.006, 0.006)
        lon = HORTOLANDIA_NEIGHBORHOODS[neighborhood]["lon"] + random.uniform(-0.006, 0.006)

        rows.append({
            "title": f"{property_type} em {neighborhood}",
            "neighborhood": neighborhood,
            "city": "Hortolândia",
            "state": "SP",
            "property_type": property_type,
            "price": round(price, 2),
            "area_m2": area,
            "bedrooms": bedrooms,
            "bathrooms": bathrooms,
            "parking_spaces": parking,
            "latitude": lat,
            "longitude": lon,
            "source": "hortolandia_structured_dataset",
            "listing_url": f"https://mock-hortolandia-imoveis.com/listing/{i}"
        })

    return pd.DataFrame(rows)