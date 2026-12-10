# Clase 33 - 9 de Diciembre del 2026

# Repaso

* RAG
  * Chunking
    * Dividir un documento en fragmentos
  * Inntegrar RAG con LLM
    * Proceso
      * Tenemos ModeloLLM por API y el Modelo de Embedings
      * Creamos nuestra base de conocimiento (en memoria por ahora) y guardamos los embedings de todos los documentos\
      * El usuario ingresa un prompt
      * Calculamos los Embedings al prompt buscabamos los doscumentos/chunks mas relaconados para armar un contexto
      * Le pasabamos el prompt mas el contexto al LLM
      * Obteniamos una respuestas contextualizada y reduciamos las alunaciones
      * Importante definir el system prompt con el comportamiento del agente
  * Hicimos un TP
    * Un chat de atencion con un FAQ (Preguntas frecuentes
    * Le hicimos una interfaz con Gradio

  
# Novedades

* La IA se rebela?
  * https://news.dropstab.com/es/aggregator/n0vggrs1-microsoft-warns-ai-is-already-communicating-in-neuralese
  * https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/
* Artex
  * https://github.com/BaaRai/ARTEX
* REA (Reverse Engineer Anything)
  * https://github.com/morluto/rea
  * https://www.youtube.com/watch?v=Tm7fqg28SIg
  * Algunos que los usan
    * REA Tick Tok
      * https://www.youtube.com/shorts/Sr9MuHiDptA
    * REA Angry Birds
      * https://www.youtube.com/shorts/Sr9MuHiDptA

# Proceso de RAG

```mermaid

flowchart TD
    %% ACTORES
    U["👤 Usuario"]
    ADM["👨‍💻 Administrador / Desarrollador"]
    LLM["🤖 Modelo de lenguaje (LLM)"]
    
    %% INGESTA
    subgraph ING["1. INGESTA DE DOCUMENTOS"]
        DOC["📄 Documentos originales<br/>PDF, DOCX, MD, RST, HTML, etc."]
        SRC["📂 Repositorio / Fuente documental"]
        EXT["Extractor de texto<br/>y metadatos"]
        CLEAN["Limpieza y normalización<br/>del contenido"]
        VALID{"¿Contenido válido<br/>para indexar?"}
        DOC --> SRC --> EXT --> CLEAN --> VALID
        VALID -- No --> DISC["Descartar o registrar error"]
    end

    %% CHUNKING
    subgraph CH["2. FRAGMENTACIÓN (CHUNKING)"]
        SPLIT["Dividir documentos<br/>en fragmentos (chunks)"]
        TOK["Tokenizador<br/>calcula tokens por fragmento"]
        LIMIT{"¿Chunk dentro<br/>del límite de tokens?"}
        ADJUST["Ajustar tamaño<br/>y solapamiento"]
        META["Asignar metadatos:<br/>documento, página, sección,<br/>ruta, habilidad, versión"]
        VALID -- Sí --> SPLIT
        SPLIT --> TOK --> LIMIT
        LIMIT -- No --> ADJUST --> SPLIT
        LIMIT -- Sí --> META
    end

    %% EMBEDDINGS
    subgraph EMB["3. GENERACIÓN DE EMBEDDINGS"]
        MODEL["Modelo de embeddings"]
        VECTOR["Convertir cada chunk<br/>en vector numérico"]
        DIM["Obtener dimensión<br/>del vector"]
        META --> MODEL --> VECTOR --> DIM
    end

    %% STORAGE
    subgraph DB["4. ALMACENAMIENTO E INDEXACIÓN VECTORIAL"]
        STORE["Guardar vector + texto<br/>+ metadatos + identificador"]
        VDB[("🗄️ Base de datos vectorial")]
        INDEX["Crear / actualizar índice<br/>vectorial"]
        READY["Colección disponible<br/>para consultas"]
        DIM --> STORE --> VDB --> INDEX --> READY
    end

    %% QUERY
    subgraph QUERY["5. CONSULTA Y RECUPERACIÓN"]
        Q["Usuario formula una pregunta"]
        QTOK["Tokenizador<br/>analiza la consulta"]
        QEMB["Modelo de embeddings<br/>genera vector de consulta"]
        SEARCH["Búsqueda por similitud<br/>en el índice vectorial"]
        FILTER["Aplicar filtros de metadatos<br/>y permisos"]
        RANK["Ordenar resultados<br/>por relevancia"]
        TOPK["Seleccionar Top-K chunks"]
        Q --> QTOK --> QEMB --> SEARCH --> FILTER --> RANK --> TOPK
        READY --> SEARCH
    end

    %% GENERATION
    subgraph GEN["6. GENERACIÓN DE RESPUESTA"]
        CTX["Construir contexto:<br/>pregunta + chunks recuperados<br/>+ instrucciones del sistema"]
        CTOK["Calcular tokens del contexto<br/>y verificar ventana disponible"]
        PROMPT["Enviar prompt al LLM"]
        ANSWER["Generar respuesta<br/>basada en el contexto"]
        SOURCES["Incluir referencias<br/>a documentos y fragmentos"]
        CTOK --> PROMPT --> ANSWER --> SOURCES
        TOPK --> CTX --> CTOK
        U --> Q
    end

    %% DELIVERY AND OPERATIONS
    SOURCES --> RESP["📨 Respuesta al usuario"]
    RESP --> U

    ADM --> SRC
    ADM --> MODEL
    ADM --> VDB
    ADM --> INDEX

    LLM --> ANSWER

```

# Base de datos Vectoriales

> Investigar cuales son las bases de datos vectoriales mas utilizadas hoy en dia y para apreder

* Bases de Datos Vectoriales
  * Base de datos Vectoriales Puras
    * ChromaDB
      * https://www.trychroma.com/products/chromadb
    * PineCone
      * https://www.pinecone.io/
    * QDrant
      * https://qdrant.tech/
    * Weviate
      * https://weaviate.io/
    * Faiss
      * https://faiss.ai/index.html
  * Base de Datos que incorporan guardar embedding
    * Bases de datos Relacionales
      * PostgreSQL
          * https://github.com/pgvector/pgvector
      * SQL Server
          * Soporta tipo de datos VECTOR
      * SQLite
        * Tiene SQLite vec para manejar vectores
    * Base de datos No Relacionales
      * MongoDB
        * MongoDB Vector Search
     
* Las bases de datos Vectoriales se utilizan para calcular los embeddigns de un texto
    * -> NO . Solamente Almacenan, indexan y buscan
    * Los modelos de Embeddings son necesesarios     

* Que base de datos elijo?
 * Depende del proyecto

* Evaluemos que base de datos de Embeeddings conviene
  
```
Que base de datos de Embeddings para RAG elijo? Depdende del proyecto?
```

* Tabla comparativa

```
| Base de datos | Modelo | Mejor caso de uso |
| :--- | :--- | :--- |
| Pinecone | Cloud gestionado (Propietario) | Producción rápida sin gestión de infraestructura |
| Qdrant | Open-source / Cloud | Alto rendimiento y filtrado estricto de metadatos |
| pgvector | Open-source (Extensión Postgres) | Proyectos que ya usan PostgreSQL y buscan simplicidad |
| Milvus | Open-source / Cloud (Zilliz) | Volúmenes masivos de datos y control fino de índices |
| Weaviate | Open-source / Cloud | Búsqueda híbrida (texto + vectores) y multi-tenancy |
| Chroma | Open-source (Embebida) | Prototipado rápido y desarrollo local |
```

# Bases de Datos Vectoriales en Pyton

## ChromaDB

* Google Colab de la clase
 * https://colab.research.google.com/drive/1sDtfgs3s6EbHaljnc2FxLTmwtRvlsOsZ?usp=sharing

* Instalar libreria de ChromaDB

```
!pip install chromadb
```

* Importar librerias y crear el modelo de embeddings

```
import chromadb
from sentence_transformers import SentenceTransformer

modelo = SentenceTransformer('all-MiniLM-L6-v2')
```

* Vamos a crear los documentos

```
documentos = [
    "Birds can fly, Dogs are Friendly and Fish can swim",
    "The president of the United Stat has declared war con comunism",
    "Rust is becoming more popular each day. Python still rules",
    "Jensen Huang is on fire. They discover he had many lovers. More than 10"
]
```

* Calculamos los embedings para cada documento

```
# Calculamos los embedings que vamos a guardar en la base de datos
embeddings = modelo.encode(documentos).tolist()

print(embedings)
print(len(embeddings[0]))
```

* Creamos la base de datos de Chroma

```
# Crear mi mase de datos de ChromaDB
client = chromadb.PersistentClient(path="./db-chroma")

collection = client.create_collection(name="docs")
```

* Observamos que creo la carpeta

<img width="648" height="229" alt="image" src="https://github.com/user-attachments/assets/7d31b177-69c0-4957-972d-90039bf1f0d2" />

* Guardamos los embedings en la base de ChromaDB

```
# Guardo los vectores en la base de ChromaDB

collection.add(
    documents=documentos,
    embeddings=embeddings,
    ids=[str(i) for i in range(len(documentos))]
)
```

* Vamos a Prbar nuestra base de ChromaDB

```
print("Ingrese una palabra en ingles para recuperar el documento que mas tenga que ver con esa palabra")
pregunta = input("Palabra :")

embeding_pregunnta = modelo.encode([pregunta]).tolist()

resultado = collection.query(
    query_embeddings=embeding_pregunnta,
    n_results=1
)

print(resultado["documents"][0])
```

> [!NOTE]
> Si usamos el modelo en ingles va bastante bien

# Tarea

* Implemetar un agente con RAG (puede ser gradio o consola)
* La base de datos vectorial debe guardarse con ChormaDB
* Se le debe preguntar al usuario la api key de groq
* El tema del que trata el bot, es a libertad de ustedes
* Se puede agarrrr y modificar el que tenian

* Una vez que lo tengan completar este link:
 * https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=FPbD6dnIlUCa1IfSyafYxE4uGCthyi9EnQYg85vv3slUN1dYMFc0WkcwRVlCRExIN0g5ODZJU0o0Qi4u
