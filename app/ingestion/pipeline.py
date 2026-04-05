from app.models import Property, PriceHistory
from app.ingestion.fake_realistic_data import generate_hortolandia_properties
from app.ingestion.cleaning import clean_properties

def run_ingestion(db, n=500):
    df = generate_hortolandia_properties(n)
    df = clean_properties(df)

    inserted = 0
    updated = 0

    for _, row in df.iterrows():
        existing = db.query(Property).filter(Property.listing_url == row["listing_url"]).first()

        if existing:
            if existing.price != row["price"]:
                existing.price = row["price"]
                db.add(PriceHistory(property_id=existing.id, price=row["price"]))
                updated += 1
        else:
            prop = Property(**row.to_dict())
            db.add(prop)
            db.flush()

            db.add(PriceHistory(property_id=prop.id, price=prop.price))
            inserted += 1

    db.commit()
    return inserted, updated