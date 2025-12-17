import duckdb
import pandas as pd
from pathlib import Path

def load_data(path: str | Path) -> pd.DataFrame:
    con = duckdb.connect()
    df = con.execute(f"SELECT * FROM read_parquet('{path}')").df()
    con.close()
    return df
