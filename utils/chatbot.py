from litellm import completion
import pandas as pd

class DataChatbot:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def chat(self, question: str) -> str:
        context = f"""
Tu es un assistant spécialisé en analyse de données publiques françaises.

DATASET :
- Sujet : Accidents corporels de la route en France
- Nombre d'accidents : {len(self.df)}
- Colonnes : {list(self.df.columns)}

STATISTIQUES CLÉS :
{self.df.describe(include="all").to_string()}

CONSIGNES :
- Réponds en français
- Sois clair, pédagogique et structuré
- Explique les tendances observées
- Propose des analyses pertinentes
- Ne fais aucune hypothèse non justifiée par les données
"""

        response = completion(
            model="ollama/mistral",
            messages=[
                {"role": "system", "content": context},
                {"role": "user", "content": question}
            ]
        )

        return response.choices[0].message.content


# from litellm import completion
# import pandas as pd

# class DataChatbot:
#     def __init__(self, df: pd.DataFrame):
#         self.df = df

#     def chat(self, message: str) -> str:
#         context = f"""
# Tu analyses des données publiques françaises sur les accidents de la route.

# Colonnes:
# {list(self.df.columns)}

# Statistiques:
# {self.df.describe().to_string()}
# """
#         response = completion(
#             model="ollama/mistral",
#             messages=[
#                 {"role": "system", "content": context},
#                 {"role": "user", "content": message}
#             ]
#         )
#         return response.choices[0].message.content
