import os
import sys

# adiciona a raiz do projeto ao path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
from app.config import settings
from app.analytics.pricing import market_summary, neighborhood_stats
from app.analytics.opportunity import find_opportunities

st.set_page_config(page_title="Hortolândia Real Estate AI", layout="wide")
st.title("🏠 Dashboard Imobiliário — Hortolândia/SP")

engine = create_engine(settings.DATABASE_URL)
df = pd.read_sql("SELECT * FROM properties", engine)

if df.empty:
    st.warning("Nenhum dado encontrado no banco.")
    st.stop()

summary = market_summary(df)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Preço Médio", f"R$ {summary['avg_price']:,.0f}")
col2.metric("Preço Mediano", f"R$ {summary['median_price']:,.0f}")
col3.metric("Preço Médio/m²", f"R$ {summary['avg_price_m2']:,.0f}")
col4.metric("Total de Anúncios", summary["total_listings"])

st.subheader("Filtros")

selected_neighborhoods = st.multiselect("Bairro", sorted(df["neighborhood"].dropna().unique()))
selected_types = st.multiselect("Tipo de imóvel", sorted(df["property_type"].dropna().unique()))

filtered = df.copy()
if selected_neighborhoods:
    filtered = filtered[filtered["neighborhood"].isin(selected_neighborhoods)]
if selected_types:
    filtered = filtered[filtered["property_type"].isin(selected_types)]

st.subheader("Preço médio por bairro")
bairro_df = neighborhood_stats(filtered)
fig1 = px.bar(bairro_df, x="neighborhood", y="avg_price_m2", text_auto=True)
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Distribuição de preços")
fig2 = px.histogram(filtered, x="price", nbins=30)
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Comparação por tipo de imóvel")
fig3 = px.box(filtered, x="property_type", y="price")
st.plotly_chart(fig3, use_container_width=True)

st.subheader("Mapa dos imóveis")
fig4 = px.scatter_mapbox(
    filtered,
    lat="latitude",
    lon="longitude",
    color="property_type",
    hover_name="title",
    hover_data=["price", "area_m2", "neighborhood"],
    zoom=11,
    height=500
)
fig4.update_layout(mapbox_style="open-street-map")
st.plotly_chart(fig4, use_container_width=True)

st.subheader("Oportunidades detectadas")
opps = find_opportunities(filtered)
if not opps.empty:
    st.dataframe(
        opps[["title", "neighborhood", "property_type", "price", "expected_price", "discount_pct"]]
        .head(20)
    )
else:
    st.info("Nenhuma oportunidade detectada.")