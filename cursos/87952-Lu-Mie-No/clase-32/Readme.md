# Clase 32 - 2 de Diciembre del 2026

# Repado

* Busqueda Semantica
    * Diferencia con la busqueda Clasica
    * Texto -> (Modelo de Embeddings) -> Embeddings
    * Coceptos
      * Embedings
      * Distacia Coseno
        * Entre -1 y 1
        * 1 los dos vectores apuntan para el mismo lugar
        * -1 si son opuestos
    * Modelos
      * all-MiniLM-L6-v2
      * paraphrase-multilingual-MiniLM-L12-v2
    * Librerias
        * SentenceTransformers (Libreria de HF)
        * torch
    * Funciones
      * cos_sim
          * Calcula la distancia Coseno entre un embeding y una lista de embedings
          * Me devuelve una lista de similitudes y me quedo con la que es mas cercana a 1
      * argmax
          * Recibe una lista y devuelve el indice el elementos mas grande (en este caso el mas cercano a 1)
          * topk < Te devuelve un ranking de los K mayores

---

# Chunking

* Dividir un documento en fragmentos

* Arranquemos con el google colab de la clase
  * https://colab.research.google.com/drive/17yH8Vf1MD5cwjZ3JWuzHAUid61EksVf9?usp=sharing
 
* Partimos de un documento extenso (en este caso un documento de preguntas y respuestas)

```python

faq = """
¿Cual es el horario de atencion?
El horario de atencion es de 9 a 18 hs
---
¿Que debo llevar para ser atendido?
Para ser atendido se debe llevar el DNI (documento nacional de indentidad) o cualquier otra forma de acreditar identidad
---
¿Cual es domicilio donde atienden?
Para acceder deben concurrir en persona a Lavalle 634
---
¿Cuales son los requisitos?
La persona debe ser mayor de 18 años residente de Argentina
---
¿Cuales son los datos de contacto?
Para cualquier duda o inconveniente enviar un correo a info@educacionit.com
"""
```

* Lo dividimos en chunks (Subdivision del documento)

```
# Dividimos el documento en chaks
chunks = faq.split("---")
chunks = [c.strip() for c in chunks]
print(chunks)
```

* Calculamos los embeddings de los chunks

```python
from sentence_transformers import SentenceTransformer, util
import torch

modelo = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

embeddings = modelo.encode(chunks)

print(embeddings)
```

> [!NOTE]
> Lo voy a probar tambien con este modelo BAAI/bge-m3

* El usuario hace una pregunta y le devolvemos el chunk mas parecido

```python
pregunta = input("Ingrese su pregunta: ")

embedding_pregunta = modelo.encode(pregunta)

similitudes = util.cos_sim(embedding_pregunta, embeddings)

indice_mayor = torch.argmax(similitudes)

print(chunks[indice_mayor])
```

* Si quiero devolver las dos preguntas mas relevantes uso el topk

```
# Vamos a mostrar ahora dos documentos mas relevanes
pregunta = input("Ingrese su pregunta: ")

embedding_pregunta = modelo.encode(pregunta)

similitudes = util.cos_sim(embedding_pregunta, embeddings)

topk_similiares = torch.topk(similitudes, 2)

# El [0] es porque indices me devuelve una matrix
for indice in topk_similiares.indices[0]:
    print(chunks[indice])
```

> [!NOTE]
> Para este ejemplo la frase "Donde atienden?" No funcionaba del todo bien a pesar de que le cambiamos el modelo y tuvimos que refinar los documentos

* Ahora una version con Gradio

```python
import gradio as gr
import torch
from sentence_transformers import util

def buscar_respuesta(pregunta):
    if not pregunta.strip():
        return "Ingrese una pregunta."

    # Generar embedding de la pregunta
    embedding_pregunta = modelo.encode(pregunta)

    # Calcular similitudes coseno
    similitudes = util.cos_sim(embedding_pregunta, embeddings)

    # Obtener el índice del chunk más similar
    indice_mayor = torch.argmax(similitudes).item()

    # Recuperar el chunk
    resultado = chunks[indice_mayor]

    return resultado


# Crear interfaz Gradio
demo = gr.Interface(
    fn=buscar_respuesta,
    inputs=gr.Textbox(
        label="Ingrese su pregunta",
        placeholder="¿Qué desea consultar?",
        lines=2
    ),
    outputs=gr.Textbox(
        label="Chunk más relevante",
        lines=8
    ),
    title="Búsqueda semántica",
    description="Ingrese una pregunta para encontrar el fragmento de texto más similar utilizando embeddings y similitud coseno.",
    submit_btn="Buscar"
)

demo.launch()
```

---
Break - Hasta y 15 
---

# RAG con LLM

* Primero sacamos una api key de groq y la ponemos en el Colab
   * https://console.groq.com/home
   * https://console.groq.com/keys
  
```python
api_key = input("Ingrese su Api Key: ")
```

* Ahora le incorporamos un LLM

```
from openai import OpenAI

# Vamos a mostrar ahora dos documentos mas relevanes
pregunta = input("Ingrese su pregunta que el asistente respondera: ")

embedding_pregunta = modelo.encode(pregunta)

similitudes = util.cos_sim(embedding_pregunta, embeddings)

topk_similiares = torch.topk(similitudes, 2)

contexto = ""
for indice in topk_similiares.indices[0]:
    contexto = contexto + " " + chunks[indice]

system_prompt = f"""
Eres un asistente de atencion al publico. 
Los usuarios te van a hacer preguntas relacionadas sobre horario de atencion, requerimientos, etc
Tu objetivo es darle una respuesta cordial y correcta basada en el contexto indicado
Si no sabes la respuesta no inventes una sino disculpate y di sinceramente que no puedes ayudar al usuario
Si te hablan de alguna cosa que no tiene que ver con el objetivo propuesto, rechaza amablemente la indicacion
El contexto es:
{contexto}
"""

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1",
)

response = client.responses.create(
    input="Explain the importance of fast language models",
    model="openai/gpt-oss-20b",
)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": pregunta
        }
    ]
)

print(response.choices[0].message.content)
```

# EJERCICIO PARA USTEDES
# GENERAR UN CHATBOT COMO EL QUE HICIMOS Y QUE TENGA UNA INTERFAZ GRADIO

* A medida que lo vayan terminando completar en: (Si no lo terminan completar igual con lo que tengan)
> https://docs.google.com/forms/d/e/1FAIpQLScNuUfxJ0VBrcfDh6I7xmwl2L7T7nqWlHOH2nJDzTh1hhw73g/viewform?usp=publish-editor

# Para el portfolio que armen no puede faltar un chatbot con un RAG

# Proxima Clases

* Bases de datos Vectoriales para Embbedings
* Almacenamiento de Embeddings en Bases de Datos SQL
  
