# #********** script to create the structure of the project***********

# import os
# from pathlib import Path

# # Dossier racine (actuel)
# root = Path.cwd()

# # Structure à créer
# folders = [
#     root / "data" / "raw",
#     root / "data" / "processed",
#     root / "scripts",
#     root / "utils"
# ]

# files = [
#     root / ".env",
#     root / "pyproject.toml",
#     root / "data" / "raw" / "caracteristiques.csv",
#     root / "data" / "raw" / "lieux.csv",
#     root / "data" / "processed" / "accidents.parquet",
#     root / "scripts" / "tp2_pipeline.py",
#     root / "utils" / "__init__.py",
#     root / "utils" / "data.py",
#     root / "utils" / "charts.py",
#     root / "utils" / "geo.py",
#     root / "utils" / "chatbot.py",
#     root / "app_streamlit.py"
# ]

# # Créer les dossiers
# for folder in folders:
#     folder.mkdir(parents=True, exist_ok=True)

# # Créer les fichiers vides si inexistants
# for file in files:
#     file.parent.mkdir(parents=True, exist_ok=True)
#     if not file.exists():
#         file.touch()

# print("Structure du projet créée avec succès !")
