# Clase 34 - 14 de Dicembre del 2026

# Repaso

* RAG
  * Base de Datos Vectoriales
    * ChromaDB
    * QDrant
      * Para .NET
    * Faiss
      * La libreria de Facebook
    * Pinecone
  * Ejemplo en Python con ChromaDB
    * Usamos el midmo modelo para carlcaular los embeddings
    * Para crear la base de datos
      * client = chromadb.PersistentClient(path="./db-chroma")
    * Organiza los documentos en collections (como tablas)
      * Crear una coleccion (como un CREATE TABLE)
          * collection = client.create_collection(name="docs")
      * Agregar elements a una coleccion (INSERT INTO / UPDATE)
          * collecion.add(documentos=..., embeddings=..., ids=)
      * Para recuperar documentos parecidos (Hacer un SELECT)
          * collection.query
  * Tarea
      * Crear un RAG
        * https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=FPbD6dnIlUCa1IfSyafYxE4uGCthyi9EnQYg85vv3slUN1dYMFc0WkcwRVlCRExIN0g5ODZJU0o0Qi4u
      * Va al portfolio
   
# Sigamos con RAG y ChromaDB

* Supongamos que tenemos que implementar un RAG para un cliente que tiene bastantes documentos
* Ponele que uso los modelos de embbedings que vimos en clase
  * all-MiniLM-L6-v2
    * Es un modelo para pruebas lo usamos. Funcionaba mejor en ingles
  * Qwen/Qwen3-Embedding-0.6B
    * Lo quiere probar Luifo
  * Otras Alterativas
    * paraphrase-multilingual-MiniLM-L12-v2
    * multilingual-e5-large

* Revisando los modelos con ChatGPT
  
| Modelo (Hugging Face) | Dimensiones del embedding | Parámetros | Tamaño aproximado (FP32) |
|---|---:|---:|---:|
| [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) | 384 | 22.7 M | 91 MB |
| [paraphrase-multilingual-MiniLM-L12-v2](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2) | 384 | 118 M | 472 MB |
| [multilingual-e5-base](https://huggingface.co/intfloat/multilingual-e5-base) | 768 | 278 M | 1.11 GB |
| [multilingual-e5-large](https://huggingface.co/intfloat/multilingual-e5-large) | 1024 | 560 M | 2.24 GB |
| [bge-m3](https://huggingface.co/BAAI/bge-m3) | 1024 | 568 M | 2.27 GB |
| [jina-embeddings-v3](https://huggingface.co/jinaai/jina-embeddings-v3) | 1024 | 572 M | 2.29 GB |
| [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | 1024 | 600 M | 2.40 GB |
| [LaBSE](https://huggingface.co/sentence-transformers/LaBSE) | 768 | 471 M | 1.88 GB |

* Como me doy cuenta si un modelo sirve o no
  * No me queda otra que hacer pruenas. Tener prompts y de antemano saber que documentos esperaria que me devuelva
* Que factores influyen que tan bien se recupera el contexto
  * El modelo elegido
  * Como armo los chunks y organizamos la informacion
      * Aca es trabajoso. Romperse la cabeza
      * A veces generar chucks con contenido solapado

> [!NOTE]
> Luiifo : Hay librerías como langchain-text-splitters para los chunks
 
* Hay modelos como los que vimos opern source, y hay modelos de embeddigs propietarios
  * Los Open Source me los tengo que descargar en la compu
  * Los Propietarios suelen ser muy granes para descargar a la compu y los uso por medio de api
 
 > [!NOTE]
> Segun ChatGPT : De hecho, en RAG productivos es muy habitual utilizar modelos propietarios de embeddings mediante API, en lugar de descargar y ejecutar modelos de Hugging Face.

 | Empresa | Modelo | Dimensiones del embedding | Características |
|---|---|---:|---|
| OpenAI | `text-embedding-3-small` | 1536 | Económico, multilingüe |
| OpenAI | `text-embedding-3-large` | 3072 | Mayor capacidad de representación, multilingüe |
| Google | `gemini-embedding-001` | Hasta 3072 | Multilingüe, texto y código |
| Google | `gemini-embedding-2-preview` | Hasta 3072 | Multimodal: texto, imágenes, audio, video y PDF |
| Cohere | `embed-v5.0-fast` | Hasta 2048 | Multilingüe, rápido, multimodal |
| Cohere | `embed-v5.0-pro` | Hasta 2048 | Mayor calidad de recuperación, multimodal |
| Voyage AI | `voyage-4-lite` | Hasta 2048 | Optimizado para costo y latencia |
| Voyage AI | `voyage-4` | Hasta 2048 | Recuperación multilingüe general |
| Voyage AI | `voyage-4-large` | Hasta 2048 | Mayor calidad de recuperación |
| Voyage AI | `voyage-code-4` | Hasta 1024 | Especializado en código |

> [!NOTE]
> Todo depende del problema, pero cuando me tope con el requerimiento de un cliente de armar un RAG, tengo que considerar que es probable que obtenga mejores resultados utilizando un modelo propietario por medio de API

> [!NOTE]
> Aca luis me pasa por la cucaracha otros modelos como Amazon (Nova 2 Multimodal Embeddings)

> [!NOTE]
> Hay plataformas Cloude como Azure que tiene sericisio como AiSearch (ahora se llama distinto) que guarda los vectores y hace calculo de los embeddings en la nube

> [!NOTE]
> Cada tanto entrar a https://developers.openai.com/api/docs y ver que novedades hay de OpenAI

* Modelos de Embeddings propietarios en la Web
  * OpenAI
    * https://developers.openai.com/api/docs/guides/embeddings
  * Google
    * https://aistudio.google.com/docs/embeddings
   
* PAara el ejemplo de calcular embeddings por api, vamos a usar google proque podemos hacerlo (con bastates limitaciones) de forma gratuita para probar

# Generando Embeddigs por API

## Generar el entorno

* En este caso vamos a prepara el entorno pero vamos a usar entornos virtuales
  * En python hasta ahora instalamos las librerias globalmente, para todo el usuario/computadora
  * El problema es que hay proyectos que necesitan versiones especificas de las liberias
     * Se acuerdan cuando en una clase tuvimos un rato largo luchando con las versiones correctas de las librerias para que funcione
     * A veces la IA incluso te hace actualizar liberias y romper los sistemas que ya funcionaban, hay que tener cuidado con esto
  * Para solucionar este tema tenemos los entornos virutal
     * Un entorno virtual instala las librerias que necesita el proyecto en un entorno aislado (una carpeta distnta, no lo la global) para que el proyecto que estamos haciendo utilice las librerias de ese sandbox y no las global de la computadora
     * Si se reompen el arbol de dependencia, se rompe solo para el proyecto y no condiciona el resto de los proyectos en la computadora
     * Contra : duplico espacio. Si instalo la misma libreria en 15 proyectos distintos que usan entornos virtuales, la tengo duplicada 15 veces

> [!NOTE]
> Tener presente que se suele trabajar con entornos virtuales siempre cuado trabajao en proyectos reales

* Python tiene su administrador de entornos virtuales pero tabien existen otras alternativas:

| Herramienta | Sitio oficial | Ventajas principales |
|---|---|---|
| **venv** | https://docs.python.org/3/library/venv.html | Herramienta estándar incluida con Python. No requiere instalaciones adicionales. Simple y liviana. |
| **virtualenv** | https://virtualenv.pypa.io/ | Alternativa a venv con más opciones de configuración. Compatible con distintas versiones de Python. |
| **Conda** | https://docs.conda.io/ | Administra entornos, paquetes Python y dependencias externas como bibliotecas C/C++. Permite instalar y seleccionar versiones de Python. Muy utilizado en Data Science y Machine Learning. |
| **Mamba** | https://mamba.readthedocs.io/ | Alternativa compatible con Conda, con resolución e instalación de paquetes más rápidas. |
| **Micromamba** | https://mamba.readthedocs.io/en/latest/user_guide/micromamba.html | Versión minimalista e independiente de Mamba. No requiere instalar una distribución completa de Conda. |
| **uv** | https://docs.astral.sh/uv/ | Muy rápido. Administra versiones de Python, entornos virtuales y dependencias. Puede reemplazar varias herramientas tradicionales como pip y virtualenv. |
| **Poetry** | https://python-poetry.org/ | Administra dependencias, entornos virtuales y empaquetado de proyectos. Utiliza pyproject.toml y archivos de bloqueo para reproducibilidad. |
| **Pipenv** | https://pipenv.pypa.io/ | Combina administración de paquetes y entornos virtuales. Utiliza Pipfile y Pipfile.lock para controlar dependencias. |
| **PDM** | https://pdm-project.org/ | Administrador moderno de proyectos y dependencias. Soporta entornos virtuales, gestión de versiones y estándares actuales de Python. |
| **Hatch** | https://hatch.pypa.io/ | Administra entornos, proyectos, builds y testing. Especialmente útil para desarrollo y distribución de paquetes Python. |
| **Pixi** | https://pixi.sh/ | Administrador multiplataforma de paquetes y entornos, basado en el ecosistema Conda. También permite gestionar dependencias que no son Python. |
| **pyenv** | https://github.com/pyenv/pyenv | Permite instalar y administrar múltiples versiones de Python. Se suele combinar con pyenv-virtualenv para gestionar entornos virtuales. |


* Creamos una carpeta para tener nuestro proyecto

```
md proyecto-rag
```

* Abrir vscode

```
code .
```

* Creamoe el entorno virtual

```
python -m venv .entorno-virtual
```

* El nomrbe .entorno-virtual es arbitrario, le podes poner el nombre que quieras
* El punto antes del nombre, es opcional, indica generamente que es una carpeta que no vamos a subir a github
  * No tiene sentido subir esta carpeta a github. El que se baja los fuentes que instale todo de nuevo

* Por eso creamos el archivo .gitignore
```
.entorno_virtual
```

> [!NOTE]
> Por convencion el nombre estandar que se usa para el entorno virtual es venv pero puse otro nombre para mostrar que uno le puede poner el nombre que quiere

* Podemos tener varios entornos virtuales por proyecto (no es tan comun)
* Antes ejecutar nuestro proyecto tenemos que pararnos el entorno virtual
  * Todas las liberias que se instalen luego que nos paramos en un entorno virtual, se instal ahi y no de forma global

* Para activar el entorno hacemos en cmd
```
<nombre-entorno>\Scripts\activate.bat
```

* En este caso en cmd
```
.entorno_virtual\Scripts\activate.bat
```

* En powershell seria

```
.\.entorno_virtual\Scripts\Activate.ps1
```

* Ahora aparece el nombre del entorno antes de la linea de comandos
```
(.entorno-virtual) C:\>
```

* Vamos a ver cuanto espacio ocupa la carpeta .entonno-virtual
 * Antes de instalar ningua libreria
   * En mi caso 25 mb

* Instalemos alguna libreria

```
pip install pandas
```

 * Luego de Instalar pandas
   * Ahora ocupa 150 MG
  
* Las librerias las instalo en

```
.entorno-virtual\Lib\site-packages
```

* Y donde las instalaba antes cuando era global?. En la carpeta del usuario de Windows

```
C:\Users\<Usuario>\AppData\Local\Programs\Python\Python313\Lib\site-packages
```

---
# Break hasta y 40
---

* Sacar una api key de google en:
  *  https://aistudio.google.com/api-keys

* Todos los codigos que vamos a usar estan en:
  * https://aistudio.google.com/docs/embeddings
 
* Crear el archivo calcular-embeddings-google.py
```
print("Vamos a calcular embeddings con la API de Google")
```

*  Lo probamos en entorno
```
python calcular-embeddings-google.py
```

* Instalar las liberias (en el entorno virtual)

```
pip install google-genai pandas scikit-learn
```

* Calculamos los embeddings de un documento

```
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
```

* Mostramos la distancia entre varios documentos

```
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
```
