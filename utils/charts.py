import plotly.express as px
import pandas as pd

def accidents_over_time(df: pd.DataFrame):
    ts = (
        df
        .groupby(df["date"].dt.to_period("M"))
        .size()
        .reset_index(name="count")
    )
    ts["date"] = ts["date"].astype(str)

    fig = px.line(
        ts,
        x="date",
        y="count",
        title="Évolution mensuelle des accidents",
        markers=True
    )
    return fig
