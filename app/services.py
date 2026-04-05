import pandas as pd
from sqlalchemy import create_engine
from app.config import settings

def load_properties_df():
    engine = create_engine(settings.DATABASE_URL)
    return pd.read_sql("SELECT * FROM properties", engine)

def load_price_history_df():
    engine = create_engine(settings.DATABASE_URL)
    return pd.read_sql("SELECT * FROM price_history", engine)