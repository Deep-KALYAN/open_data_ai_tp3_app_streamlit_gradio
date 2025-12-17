import gradio as gr
import pandas as pd
from utils.data import load_data
from utils.chatbot import DataChatbot
from utils.geo import create_map

df = load_data("data/processed/accidents.parquet")
bot = DataChatbot(df)

def chat_fn(message, history):
    return bot.chat(message)

with gr.Blocks(title="Accidents de la route - France") as app:
    gr.Markdown("# 🚦 Accidents de la route – France")

    gr.Markdown("## 🗺️ Carte")
    gr.Plot(create_map(df))

    gr.Markdown("## 🤖 Assistant IA")
    gr.ChatInterface(
        fn=chat_fn,
        examples=[
            "Observe-t-on une saisonnalité des accidents ?",
            "Quels départements sont les plus touchés ?",
            "Quelles politiques publiques peut-on proposer ?"
        ]
    )

app.launch()
