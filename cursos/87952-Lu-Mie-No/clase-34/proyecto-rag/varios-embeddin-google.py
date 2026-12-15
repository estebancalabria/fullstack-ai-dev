from google import genai
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

print("Vamos a calcular embeddings con la API de Google")

api_key = input("Introduce tu API key de Google: ")

client = genai.Client(api_key=api_key)

documento = [
    "Cual es es el sentido de la vida",
    "Cual el proposito de la existencia",
    "Como hago una tortilla"
]

result = client.models.embed_content( 
    model="gemini-embedding-001",
    contents=documento
)

print("Documentos:", documento)

df = pd.DataFrame(
    cosine_similarity([e.values for e in result.embeddings]),
    index=documento,
    columns=documento,
)

print(df)
