# 🚦 TP3 — Application Data Interactive avec Chatbot

## 📌 Sujet
Analyse des accidents corporels de la route en France à partir de données ouvertes du gouvernement français.

Source :
https://www.data.gouv.fr

---

## 🧱 Architecture
- TP2 : Pipeline de nettoyage et transformation (CSV → Parquet)
- TP3 : Application interactive Streamlit / Gradio
- LLM : Mistral (local via Ollama)

---

## 📊 Fonctionnalités
- Carte interactive des accidents
- Filtres par département
- Évolution temporelle des accidents
- Export des données filtrées
- Assistant IA pour interroger les données

---

## 🛠️ Installation

```bash
uv add pandas duckdb pyarrow plotly streamlit litellm python-dotenv requests gradio

uv sync

uv run python scripts/tp2_pipeline.py

uv run streamlit run app_streamlit.py
-- Running on local URL:  http://127.0.0.1:8501

uv run python app_gradio.py
-- Running on local URL:  http://127.0.0.1:7860


```


### 🤖 Exemples de questions IA

Quelles sont les tendances principales ?

Observe-t-on une saisonnalité ?

Quels départements sont les plus accidentogènes ?

### 👨‍🎓 Contexte pédagogique

Projet réalisé dans le cadre du module Open Data & IA — IPSSI