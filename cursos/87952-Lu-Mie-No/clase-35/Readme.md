# Clase 35 - 16 de Diciembre 2026

# Repaso

* Entornos Virtuales
  * Distintas alternativas para entornos virtuales como conda
  * Usamos venv que es el que viene por defecto en python
  * Pro
    * Cada proyecto tiene su propia copia de las librerias
    * No se pisan las dependencias entre proyectos
  * Contra
    * Duplicamos las librerias por proyecto
    * Ocupa mas espacio en disco
  * Creacion
    * python -m venv <nombre>
  * Activacion
    * .<nombre>/Scripts/activate.bat
* Busquedas Semantica
    * Comparativa de modelos de Embeddings
      * Propietarios
      * Open Source
    * Calculamos embeddings utilizando la api de google


# Novedades

* El tema de los hackeos
  * https://www.instagram.com/p/Dg85ZE6okCr/
* DeepSeek Flash para tareas agenticas y uso ordenador
  * https://www.infobae.com/america/agencias/2026/12/15/deepseek-lanza-v41-flash-1214-su-nuevo-modelo-de-ia-que-mejora-en-tareas-agenticas-codificacion-y-uso-del-ordenador/https://www.infobae.com/america/agencias/2026/12/15/deepseek-lanza-v41-flash-1214-su-nuevo-modelo-de-ia-que-mejora-en-tareas-agenticas-codificacion-y-uso-del-ordenador/
  * Luis lo usa en OpenCode : https://opencode.ai/
    * Corre el modelo DeepSeek flash en la nube
    * Alternativa a Claude Code, Codex, Github Copilot CLI

# Skills

* Posteo nuevo del profe
  * https://www.instagram.com/p/DhBcti9FcdX/?img_index=1

# Tool Use / Function Calling

* Hasta ahora hicimos un agente con contexto, Rag, pero falta que el agente pueda interacturar con el mundo
* Por ejemplo
  * Consultar el estado de un pedido en la base de datos
  * Comprar una accion online
  * Ejecutar un calculo con una funcion de python
  * Registrar un evento en un calendario

* Antes
  * (prompt) -> (contexto) -> (usaba rag para obtener informacion mas precisca) -> (respuesta)
      * No pueden interactuar con el mundo exterior
      * Solo obtienen informacion
* Ahora
  * Le doy al agente una serie de herramientas/funciones que el puede usar
  * (prompt) -> (contexto) -> (usaba rag para obtener informacion mas precisca) -> (el agente decide ejecutar una herramienta) -> (respuesta)
    * Por lo general primero el agente manifiesta la intencion de ejecutar una herramienta (mandar un correo)
    * El orquestador (el codigo en python que hacemos nosotros) es el que ejecuta la herramienta y le da la respuesta al agente
    * Con eso el agente ahora si ejecuta la herramienta
   
* Ejemplo
    * Primero le informamos al llm cuales son las herramientas que tiene (ej: agendar_cita)
    * Prompt "Agendame una cita con el doctor maniana"
    * LLM " Necesito ejecutar la herramienta agendar_cita con fecha 17/12/2026
    * Orqustador : ejecuta la herramienta agendar_cita con fecha 17/12/2026 y le da el resultado al agente
    * LLM: Responde "Se ha agendado una cita con tu doctor maniana "

```mermaid
sequenceDiagram
    autonumber
    actor Usuario
    participant LLM
    participant Orquestador
    participant Herramienta as agendar_cita()

    Note over LLM: Se le informan las herramientas disponibles<br/>y sus parámetros

    Usuario->>LLM: Agendame una cita con el doctor mañana
    LLM->>LLM: Identifica que necesita utilizar agendar_cita()
    LLM-->>Orquestador: Solicitud de ejecución<br/>agendar_cita(fecha="2026-12-17")
    Orquestador->>Herramienta: Ejecuta agendar_cita(fecha="2026-12-17")
    Herramienta-->>Orquestador: Resultado: cita agendada correctamente
    Orquestador-->>LLM: Devuelve el resultado de la herramienta
    LLM->>LLM: Interpreta el resultado
    LLM-->>Usuario: Tu cita con el doctor fue agendada para mañana
```

> [!NOTE]
> Es algo que esta previsto para invocar una api

* Documentacion
  * https://developers.openai.com/api/docs/guides/function-calling
  * Soporte para tool calling segun el modelo
    * Hay que elegir un modelo que soporte tool use
    * Nos podemos fijar la ficha del modelo que queremos usar
      * https://console.groq.com/docs/model/llama-3.1-8b-instant
    * Este por ejemplo no soporta tool use
      * https://console.groq.com/docs/model/meta-llama/llama-prompt-guard-2-22m

 <img width="592" height="182" alt="image" src="https://github.com/user-attachments/assets/596053e2-a9c9-470d-8c74-5e5a0e75c790" />

# MCP

* Model contexto Protocol
* Ya sabemos que los modelos tienen tool use
* Imagineen que desarramos varias aplicaciones y todas necesitan las mismas herramientas
  * Habria que immplentar la intergracion en cada aplicacion
  * Que pasa si ademas queremos usar esas herramientas en agentes que no programamos nosotros
    * Github copilot
    * Claude code
* Aca aparece MCP
  * Un protocolo abierto que estandariza como las aplicacions de IA con herramientas y fuentes de informacion
  * Para separar las herramientas de las aplicaciones de IA que las utilizan
 
* Tool USE : Permite al modelos solicitar la ejecucion de herramientas
* MCP : Estandarizar como las herramientas se descrubren y se ponen a disposicion de las aplicaciones de IA

* Catalogo de Servidores MCP
  * https://mcp.so/collections/free-mcp-servers

---
Break
Hasta y 15
---

# Tool Use en python

* Colab de la clase
  * https://colab.research.google.com/drive/1fGhCbfbjG41PbXqbMuHA7Irjy8cozbmx?usp=sharing
 
* Scar una api key de Groq
 * IR a https://console.groq.com/keys
 * Copiar la API en un lugar seguro

* Creamos nuestra tool

```python
import random

def obtener_clina(ciudad):

    temperaturas = [0, 5, 10, 15, 20, 25, 30, 35]
    condiciones = ["soleado", "nublado", "lluvioso", "ventoso"]

    clima = {
        "ciudad" : ciudad,
        "temperatura" : random.choice(temperaturas),
        "condicion" : random.choice(condiciones)
    }

    return clima
```

* Creamos el array de tools para informar las herramienas al llm con IA

```python
tools = [
    {
        "type": "function",
        "function": {
            "name": "obtener_clima",
            "description": "Obtiene la temperatura y las condiciones climáticas de una ciudad.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ciudad": {
                        "type": "string",
                        "description": "Nombre de la ciudad"
                    }
                },
                "required": ["ciudad"],
                "additionalProperties": False
            }
        }
    }
]
```

* Creamos el cliente de Groq

```
from openai import OpenAI

api_key = input("Ingrese su API Key: ")

cliente = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)
```

* Ejemplo donde le preguntas algo que no tiene que ver con el clima

```
import json

system_prompt = """
Eres un agente encargado de responder preguntas sobre el clima.
Si te pregutnan sobre algo que no tiene que ver con el clima o no se puede inferir del clima rechaza amablemente la solicitud
"""

prompt = "Quien descrubrio america?"

respuesta = cliente.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}
    ],
    tools=tools,
    tool_choice="auto"
)

print(respuesta.model_dump_json(indent=4))
```

* Me devuelve

```
{
    "id": "chatcmpl-bf041c2b-5413-469e-8462-2ab7802e9dd9",
    "choices": [
        {
            "finish_reason": "stop",
            "index": 0,
            "logprobs": null,
            "message": {
                "content": "Lo siento, pero no puedo responder a esa pregunta.",
                "refusal": null,
                "role": "assistant",
                "annotations": null,
                "audio": null,
                "function_call": null,
                "tool_calls": null,
                "reasoning": "The user asks: \"Quien descubrió America?\" They want who discovered America. This is a historical question, not about weather. According to policy, we must refuse or not comply. The instruction says: \"Si te pregutnan sobre algo que no tiene que ver con el clima o no se puede inferir del clima rechaza amablemente la solicitud\". So we should refuse politely."
            }
        }
    ],
    "created": 1797465556,
    "model": "openai/gpt-oss-20b",
    "object": "chat.completion",
    "moderation": null,
    "service_tier": "on_demand",
    "system_fingerprint": "fp_98015c7bb9",
    "usage": {
        "completion_tokens": 100,
        "prompt_tokens": 191,
        "total_tokens": 291,
        "completion_tokens_details": {
            "accepted_prediction_tokens": null,
            "audio_tokens": null,
            "reasoning_tokens": 80,
            "rejected_prediction_tokens": null
        },
        "prompt_tokens_details": null,
        "queue_time": 0.003019468,
        "prompt_time": 0.012065948,
        "completion_time": 0.110275858,
        "total_time": 0.122341806
    },
    "usage_breakdown": null,
    "x_groq": {
        "id": "req_01ma0mqh48emgvz66mqchktf41",
        "seed": 611706261
    }
}
```

* Vemos que la respuesta es
   * "content": "Lo siento, pero no puedo responder a esa pregunta.",
* Tambien vemos que
  *  "tool_calls": null,
  *  El modelo no me pide llamar a ninguna herramienta

* Si le hago una pregunta del clima

```
import json

system_prompt = """
Eres un agente encargado de responder preguntas sobre el clima.
Si te pregutnan sobre algo que no tiene que ver con el clima o no se puede inferir del clima rechaza amablemente la solicitud
"""

prompt = "Quien descrubrio america?"

respuesta = cliente.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}
    ],
    tools=tools,
    tool_choice="auto"
)

print(respuesta.model_dump_json(indent=4))
```

* Responde

```
{
    "id": "chatcmpl-0690325f-71d3-42d2-a869-26be83310e4f",
    "choices": [
        {
            "finish_reason": "tool_calls",
            "index": 0,
            "logprobs": null,
            "message": {
                "content": null,
                "refusal": null,
                "role": "assistant",
                "annotations": null,
                "audio": null,
                "function_call": null,
                "tool_calls": [
                    {
                        "id": "fc_8af18e33-50ef-48b6-9dc6-3980738638e1",
                        "function": {
                            "arguments": "{\"ciudad\":\"Buenos Aires\"}",
                            "name": "obtener_clima"
                        },
                        "type": "function"
                    }
                ],
                "reasoning": "We need to answer a climate question about Buenos Aires. We can use function obtener_clima with city \"Buenos Aires\". We need to provide answer. Provide climate info and suggestion for outfit. Also ensure we don't mention other irrelevant info. Let's call function."
            }
        }
    ],
    "created": 1797465817,
    "model": "openai/gpt-oss-20b",
    "object": "chat.completion",
    "moderation": null,
    "service_tier": "on_demand",
    "system_fingerprint": "fp_c5a89987dc",
    "usage": {
        "completion_tokens": 78,
        "prompt_tokens": 200,
        "total_tokens": 278,
        "completion_tokens_details": {
            "accepted_prediction_tokens": null,
            "audio_tokens": null,
            "reasoning_tokens": 52,
            "rejected_prediction_tokens": null
        },
        "prompt_tokens_details": null,
        "queue_time": 0.208800599,
        "prompt_time": 0.087584486,
        "completion_time": 0.088608444,
        "total_time": 0.17619293
    },
    "usage_breakdown": null,
    "x_groq": {
        "id": "req_01ma0mzgctepetaprtz87ghy8d",
        "seed": 955386688
    }
}

```

* Aca observo que:
 *  tool_cals no esta vacio
 *  El modelo me pide usar la herramienta
 *  A cada invocacion solicitada (a cada solicitud) le pone un id
    * "id": "fc_8af18e33-50ef-48b6-9dc6-3980738638e1",
 * El cotent es nulo

* Codigo que uso cuando el llm me pide una tool call

```
import json

system_prompt = """
Eres un agente encargado de responder preguntas sobre el clima.
Si te pregutnan sobre algo que no tiene que ver con el clima o no se puede inferir del clima rechaza amablemente la solicitud
"""

prompt = "Que clima hace en Buenos Aires? Como me visto para salir a la calle?"

respuesta = cliente.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}
    ],
    tools=tools,
    tool_choice="auto"
)

mensaje_respuesa_ia = respuesta.choices[0].message

if mensaje_respuesa_ia.tool_calls:
    tool_call = mensaje_respuesa_ia.tool_calls[0]
    function_name = tool_call.function.name
    id = tool_call.id

    if function_name == "obtener_clima":
        arguments = json.loads(tool_call.function.arguments)
        ciudad = arguments["ciudad"]
        clima = obtener_clina(ciudad)

        message_respuesta_llamada_herramienta = {
            "role": "tool",
            "content": json.dumps(clima),
            "tool_call_id": id,
        }  

        segunda_respuesta = cliente.chat.completions.create(
          model="openai/gpt-oss-20b",
          messages=[
              {"role": "system", "content": system_prompt},
              {"role": "user", "content": prompt},
              #El anterior que me devolvio la IA
              mensaje_respuesa_ia,
              message_respuesta_llamada_herramienta
              ]
        )

        print(segunda_respuesta.model_dump_json(indent=4))
```

* La repsuesta es:

```
{
    "id": "chatcmpl-22f08246-03e5-421e-8f60-2d921f45e89e",
    "choices": [
        {
            "finish_reason": "stop",
            "index": 0,
            "logprobs": null,
            "message": {
                "content": "En Buenos Aires hace **30 °C** y está **ventoso**.  \nPara salir a la calle, lo ideal es:\n\n- **Ropa ligera**: camiseta o blusa de algodón.\n- **Capa ligera**: un suéter ligero o chaqueta corta en caso de que el viento sea más fuerte.\n- **Protección solar**: gorro o sombrero y gafas de sol si vas a estar mucho tiempo al aire libre.\n- **Calzado cómodo**: sandalias o zapatos cerrados ligeros, según tu actividad.  \n\nSi el viento se intensifica, una chaqueta ligera y un pañuelo podrían ayudarte a protegerte. ¡Disfruta tu día!",
                "refusal": null,
                "role": "assistant",
                "annotations": null,
                "audio": null,
                "function_call": null,
                "tool_calls": null
            }
        }
    ],
    "created": 1797466619,
    "model": "openai/gpt-oss-20b",
    "object": "chat.completion",
    "moderation": null,
    "service_tier": "on_demand",
    "system_fingerprint": "fp_f102a3179c",
    "usage": {
        "completion_tokens": 146,
        "prompt_tokens": 219,
        "total_tokens": 365,
        "completion_tokens_details": null,
        "prompt_tokens_details": null,
        "queue_time": 0.074213376,
        "prompt_time": 0.010627388,
        "completion_time": 0.154529502,
        "total_time": 0.16515689
    },
    "usage_breakdown": null,
    "x_groq": {
        "id": "req_01ma0nqzr2ef09n2df1crw5acq",
        "seed": 1264334852
    }
}

```
