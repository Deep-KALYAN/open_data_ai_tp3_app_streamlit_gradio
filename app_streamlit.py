import streamlit as st
from utils.data import load_data
from utils.geo import create_map
from utils.chatbot import DataChatbot
from utils.charts import accidents_over_time

st.set_page_config(page_title="Accidents de la route", layout="wide")

df = load_data("data/processed/accidents.parquet")


# --- Sidebar filters ---
st.sidebar.header("🔍 Filtres")

departements = sorted(df["departement"].dropna().unique())

selected_deps = st.sidebar.multiselect(
    "Département",
    options=departements,
    default=departements
)

df_filtered = df[df["departement"].isin(selected_deps)]

# -----------------------------


st.title("🚦 Accidents de la route – France")

st.metric("Nombre d'accidents", len(df_filtered))

st.header("🗺️ Carte des accidents")
st.plotly_chart(create_map(df_filtered), use_container_width=True)

st.header("📈 Évolution temporelle")
st.plotly_chart(
    accidents_over_time(df_filtered),
    use_container_width=True
)

st.header("⬇️ Export des données")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Télécharger les données filtrées (CSV)",
    data=csv,
    file_name="accidents_filtres.csv",
    mime="text/csv"
)

st.header("🤖 Assistant IA")
bot = DataChatbot(df_filtered)

question = st.text_input("Posez une question sur les données")

if question:
    with st.spinner("Analyse en cours..."):
        st.write(bot.chat(question))
