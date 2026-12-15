from google import genai

print("Vamos a calcular embeddings con la API de Google")

api_key = input("Introduce tu API key de Google: ")

client = genai.Client(api_key=api_key)

documento = "Este es un ejemplo de texto para calcular embeddings con la API de Google."

result = client.models.embed_content( 
    model="gemini-embedding-001",
    contents=documento
)

print("Documento:", documento)
print("Embedding calculado:", result.embeddings[0].values)
print("Longitud Embedding:", len(result.embeddings[0].values))