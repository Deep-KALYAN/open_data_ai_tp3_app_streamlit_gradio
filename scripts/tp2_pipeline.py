import pandas as pd
from pathlib import Path

RAW = Path("data/raw")
OUT = Path("data/processed/accidents.parquet")

print("🚀 TP2 pipeline started")

# -----------------------------
# Load CSVs
# -----------------------------
carac = pd.read_csv(
    RAW / "caract-2024.csv",
    sep=";",
    low_memory=False
)

lieux = pd.read_csv(
    RAW / "lieux-2024.csv",
    sep=";",
    low_memory=False
)

# -----------------------------
# Normalize column names
# -----------------------------
carac.columns = carac.columns.str.lower()
lieux.columns = lieux.columns.str.lower()

# -----------------------------
# Build proper date column
# -----------------------------
carac["date"] = pd.to_datetime(
    carac["an"].astype(str)
    + "-"
    + carac["mois"].astype(str)
    + "-"
    + carac["jour"].astype(str),
    errors="coerce"
)

# -----------------------------
# Merge datasets
# -----------------------------
df = carac.merge(lieux, on="num_acc", how="inner")

# -----------------------------
# Select useful columns
# -----------------------------
df = df[
    [
        "num_acc",
        "date",
        "hrmn",
        "dep",
        "com",
        "lat",
        "long",
        "lum",
        "agg",
        "int",
        "atm",
        "vma"
    ]
]

# -----------------------------
# Rename columns
# -----------------------------
df = df.rename(columns={
    "lat": "latitude",
    "long": "longitude",
    "dep": "departement",
    "com": "commune",
    "vma": "vitesse_max"
})

# -----------------------------
# Fix decimal commas in geo coords
# -----------------------------
df["latitude"] = (
    df["latitude"]
    .astype(str)
    .str.replace(",", ".", regex=False)
    .astype(float)
)

df["longitude"] = (
    df["longitude"]
    .astype(str)
    .str.replace(",", ".", regex=False)
    .astype(float)
)

# -----------------------------
# Drop invalid rows
# -----------------------------
df = df.dropna(subset=["latitude", "longitude", "date"])

# -----------------------------
# Save parquet
# -----------------------------
OUT.parent.mkdir(parents=True, exist_ok=True)
df.to_parquet(OUT, index=False)

print("✅ Pipeline finished")
print("📊 Final shape:", df.shape)
print(df.head())
