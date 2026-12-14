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
 
  
