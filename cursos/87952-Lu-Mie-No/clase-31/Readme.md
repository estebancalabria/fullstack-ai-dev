# Clase 31 - 30 de Noviembre del 2026

# Repaso

* Administradores de paquetes
  * Pip
  * Npm
    * Crea la carpeta node_modules
* AIDE
  * Scaffolding
    * Base44
      * Crearmos un proyecto
      * Usamos npm para ejecutarlo
  * Agentes
      * Skills 
      * Context engineering
        * Custom Instructions
          * .github/copilot-instructions.md
* Clase de Empleabilidad
  * Filtros ATS
  * Generar un CV para pasar los Filtos ATS
  * Importancia de Linkedin
   * Foto con una vuena presentacion
  * Tener un github
     * Generar un portfolio con proyectos propios alli
  * Tips Para entrevistas
    * Siempre hacer preguntas cuando te dan lugar
    * No decir un valor exacto del salario
    * Practicar antes conla IA
    * Preguntar cual es la necesidad del puesto
    * Informarse antes sobre la empresa

---

# Sills

* Guia de Referencia
 * https://www.skills.sh/

# Rag (Retrival Augmented Generation)

* Teoria
  * https://www.instagram.com/p/C-qz5rBxByW/?img_index=1

* El corazon del funcionamiento de ChatGPT
* Poder capturar el significado semantido de un texto
  * No textualmente lo que dice sino el significado

## Busqueda Clasica

* La busueda clasica de texto es una busqueda textual
* Si tengo la frase "El perro es malo"
  * Si busco "perro" lo va encontrar en la 3 posicion
  * Pero si busco la palabra "firulais" no la va a encontrae

## Busqueda semantica

* Una busqueda semantica me permitiria si tengo un documento que dice "El perro es malo" poder ubicarlo ante busquedas como
  * El can me mordio
  * El lazarillo es muy agresivo

## Como funciona la busqeuda semantica

* Un embeding es una representacion vectorial numerica de una plabra, o una frase, o un documento
*   "El perro es malo" ---> Embeding ---> [ 0.32,  0.32, 0.54, 0.67... ]
*   El que genera un embeding es un modelo de IA
     *  Modelos de IA de embeddings que convierten un documento en un vector de una longitud fija
     *  Model de Embeddigns Edt-embed-10 (modelo inventado)
         *  Convierte cualquier documento en un vector de longitud 10
     *  La longitud del vector resultante depende del modelo
 
*  El principio las palabras o documentos tiene un embeding aleatorio
*  Arrancamos con vectores aleatorios
  *  Perro --> [1,4,5,1,2]
  *  Canino --> [12,344,545,545,545]
* Despues el proceso de entrenamiento y a medida que le vamos ofreciendo millones de texto la IA se da cuenta que Perro y Cannino son sinonimos y luego del proceso de entrenamiento nos queda:  
  *  Perro --> [1, 1, 1, 1, 1]
  *  Canino --> [1, 1 , 1, 1, 1.32]

* Una vez que termino el entrenamiento esos valores no se tocan y depend del modelo
  * Encoder : Convierte un documento en un vector de embeddings

## Distancia Coseno

<img width="750" height="370" alt="image" src="https://github.com/user-attachments/assets/1131b948-befc-43b9-98e0-2cd5ff34ad67" />

> [!NOTE]
> Para calcular la distancia enntre dos vectores se utiliza la distancia coseno, que es una medida que nos dice si dos vectores apuntan en la misma direccion

* Si la distnacia coseno es 1 -> Los dos vectores apuntan para el mismo lado (ejemplo [1,1] y [2,2]
* Si la distancia coseo es -1 son apuestos
 
## Embeddings y Tokens

* Los tokens son la unidad minima en las que un modelo de IA divide el texto para procesarlo
* Los embedings so una representacion numerica vectorial que captura el significado semantico del contenido (ej: el prompt que le ponemos a la IA)
* Primero el texto se divide en tokens, luego el modelo de embedinss transoforma esos tokens en vectores en vectores numericos
* Si ingreso en un LLM la frase "Hola que tal" son 3 tokens pero al convertise en un embeddings se puede generar un vector de cietos o miles de dimensiones (la misma cantidad de dimensiones que si le ingreso el libro entero de Harry potter)

## Base de datos de Embedings

* Son base de datos que almacenan vectores.
* Cada documento que quiero guardar en una base datos elijo un modelo y lo transformo en embedding
* El embedding lo guardo en la base de datos
* Cuando el usuario hace una busqueda, devuelveo aquellos documentos (vectores) que esten a cierda distancia del embeding que ingreso el usuario

> [!NOTE]
> Los embeddings y el RAG convierten el significado semantido de los documentos en distancias vectoriales

## USOS

* Las bases de datos de embeddings se utilizan cuando queres permitir busquedas semanticas
   * Por ejemplo permitir que un usuario busque en cientos de documentos por significado y no por valor textual
* Los embeddings y el RAG son el corazon de los agentes conversacionales que requieren consultar informacion
   * Antes:
      * (Usuario pregunta) -> (LLM responde)
   * Despues
     * (Usuario  pregunta) -> (Orquestador se fija en el RAG que documentos tienen que ver con lo que pregunta el cliente) -> LLM responde con el contexto ampliado
    
* Tengo los manuales
   * Para cada manual uso un modelo de embeddings y le calculo el embedding (Vector)
   * Ese vector se guarda en una base de datos vectorial
    

## Modelos de Embeddings

* Modelos de Embeddings y logitud del vector
   * Word2Vec  ->  Vectores de longitud 100
   * Bert Large -> Vectores de longitud 1024
   * text-embedding-3-large ->  Vectores de longitud 3072

---
# BREAK hasta y 15
---

## Setup Google Colab

* https://colab.research.google.com/drive/1SgXukQ16Iuu46UN3uai5udknSumORGBC?usp=sharing

## Nuestro Hola mundo de Embbeddings en Python

* Vamos a usar este modelo
  * https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
* Vamos a usar la libreria Sentence Transformers
  * Es una libreria de HF
  * Utiliza pytorch por detras
  * Permite convertir texto en embeddings

* Fuente de datos
```
documentos = [
    "Python es un lenguaje de programacion facil de usar",
    "Donald Trump sube los aranceles a las importaciones",
    "Los mamiferos de Alaska migran cuando cambia la estacion",
    "Se descubre un nuevo amante de la China Suarez"
]
```

* Descargamos el modelo del HF
```
from sentence_transformers import SentenceTransformer, util

modelo_embeddings = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')

print(modelo_embeddings)
```

* Calculamos los embeddings de los documentos
```python
embeddings = modelo_embeddings.encode(documentos)
```

* Explorando lo que devuelve el metodo encode
```python
print("Los embedings son de typo:")
print(type(embeddings))

print("Todos los documento los convertimos en una lista de embeddings:")
print(embeddings)

print("En total tenemos tantos embeddings como documentos:")
print(len(embeddings))

print("Si quiero ver el primer Embedding:")
print(embeddings[0])

print("Que es un array de numpy")
print(type(embeddings[0]))

print("Segun el modelo que elegimos cada embeding tiene la siguiente longitud")
print(len(embeddings[0]))
```

* Vamos a hacer la busqeuda semantica, primero el usuario pregunta

```python
pregunta = input("Que desea saber asi busco los docuemntos relacionados: ")

embedding_pregunta = modelo_embeddings.encode(pregunta)
```

* Vemos el embedding de lo que pregunta

```python
pregunta = input("Que desea saber asi busco los docuemntos relacionados: ")

embedding_pregunta = modelo_embeddings.encode(pregunta)
```

* Ejemplo completo

```
from sentence_transformers import util
import torch

pregunta = input("Que desea saber asi busco los docuemntos relacionados: ")

embedding_pregunta = modelo_embeddings.encode(pregunta)

similitudes = util.cos_sim(embedding_pregunta, embeddings)[0]

#Las similitudes me devvuelve un valor entre -1 y 1. 
# Cuanto mas cercano a 1, mas parecidos son
print(similitudes)

maximaSimilitud = max(similitudes)
posicionMaximaSimilitud = torch.argmax(similitudes)

print(f"La maxima similutud es {maximaSimilitud} correspondiente al documento {posicionMaximaSimilitud}")

print(documentos[posicionMaximaSimilitud]);
```
