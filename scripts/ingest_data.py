from app.database import SessionLocal
from app.ingestion.pipeline import run_ingestion

if __name__ == "__main__":
    db = SessionLocal()
    inserted, updated = run_ingestion(db, n=500)
    print(f"Inseridos: {inserted}")
    print(f"Atualizados: {updated}")