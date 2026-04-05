from app.utils import create_tables
from app.database import SessionLocal
from app.ingestion.pipeline import run_ingestion
from app.services import load_properties_df
from app.ml.train import train_models

if __name__ == "__main__":
    print("1) Criando tabelas...")
    create_tables()

    print("2) Inserindo dados...")
    db = SessionLocal()
    inserted, updated = run_ingestion(db, n=500)
    print(f"Inseridos: {inserted} | Atualizados: {updated}")

    print("3) Carregando dados...")
    df = load_properties_df()

    print("4) Treinando modelo...")
    results, best = train_models(df)

    print("\nResultados dos modelos:")
    print(results)
    print(f"\nMelhor modelo: {best}")

    print("\nProjeto pronto para uso.")
    print("Agora rode:")
    print("streamlit run app/dashboard/main.py")