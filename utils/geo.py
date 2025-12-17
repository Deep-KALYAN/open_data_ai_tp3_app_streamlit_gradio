import plotly.express as px
import pandas as pd

def create_map(df: pd.DataFrame):
    fig = px.scatter_mapbox(
        df.sample(min(5000, len(df))),
        lat="latitude",
        lon="longitude",
        color="departement",
        zoom=5,
        height=600
    )
    fig.update_layout(
        mapbox_style="open-street-map",
        margin={"r":0,"t":0,"l":0,"b":0}
    )
    return fig
