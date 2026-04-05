# 🏠 Hortolândia Real Estate AI

Plataforma de inteligência imobiliária desenvolvida em Python para análise de mercado, previsão de preços, detecção de oportunidades, visualização geográfica e exposição de dados via API.

Este projeto foi construído com foco em **automação, análise de dados, machine learning e backend**, utilizando um caso de uso aplicado ao mercado imobiliário de **Hortolândia/SP**.

---

## 🚀 Funcionalidades

- Estruturação e ingestão de dados imobiliários
- Armazenamento em banco de dados relacional (SQLite)
- Dashboard interativo com Streamlit + Plotly
- Análise de preços por bairro e tipo de imóvel
- Modelo preditivo de preços com Machine Learning
- Detecção automática de imóveis abaixo do valor de mercado
- Visualização geográfica em mapa
- API REST com FastAPI
- Sistema de alertas por e-mail e Telegram

---

## 🧠 Objetivo do Projeto

Simular uma plataforma de inteligência de mercado para investidores, corretores ou analistas imobiliários, permitindo:

- acompanhar tendências de preço
- identificar regiões com maior valorização
- encontrar oportunidades abaixo da média
- prever preços de imóveis com base em características

---

## 🛠️ Tecnologias Utilizadas

### Linguagem
- Python

### Dados e análise
- Pandas
- NumPy
- SQLAlchemy

### Machine Learning
- Scikit-learn
- XGBoost
- Joblib

### Dashboard e visualização
- Streamlit
- Plotly
- Folium

### Backend / API
- FastAPI
- Uvicorn

### Integrações
- Requests
- Telegram Bot API
- SMTP (e-mail)

---

## 📂 Estrutura do Projeto

```bash
hortolandia-real-estate-ai/
│
├── app/
│   ├── ingestion/        # geração, limpeza e ingestão de dados
│   ├── analytics/        # métricas, oportunidades e geolocalização
│   ├── ml/               # treino e previsão de modelos
│   ├── notifications/    # alertas por e-mail e Telegram
│   ├── api/              # endpoints da API REST
│   └── dashboard/        # dashboard Streamlit
│
├── data/
│   ├── models/           # modelos treinados
│   ├── maps/             # mapas HTML gerados
│   ├── exports/          # relatórios/exportações
│   └── real_estate.db    # banco SQLite
│
├── scripts/              # scripts operacionais
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md