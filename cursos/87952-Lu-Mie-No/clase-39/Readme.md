# Clase 39 - 30 de Diciembre del 2026

# Repaso

* Python
  * Llamadas Asincronicas
* Model Context Protocol
  * Crear un servidor MCP
  * Consumir un servidor MCP
    * Desde python
    * Nos conectamos a un servidor externo y listamos sus herramientas


# Novedades

* Anthropic y la privacidad en la mira
  * https://radiomitre.cienradios.com/tecnologia/claude-la-ia-de-anthropic-recopilaba-datos-de-las-computadoras-la-empresa-pidio-disculpas/
* Mas noticias de seguridad
  * https://es.euronews.com/2026/12/30/google-asegura-que-un-hacker-ha-robado-codigo-de-dos-modelos-gemini-de-ia

# Repaso de Tool Use

* Creamos un proyecto de VSCode

* Creamos un archivo .env y el .gitignore para que no suba el .env

* Crear una api key de Groq y la copiamos en el .env

```
GORQ_API_KEY=...
```

> [!NOTE]
> El .env tiene datos sensibles por lo que no lo vamos a subir al github

* Leemos el contenido desde python

```python
from dotenv import load_dotenv
import os

# Cargar archivo .env
load_dotenv()

# Leer y mostrar la variable
api_key = os.getenv("GORQ_API_KEY")

print("GORQ_API_KEY:", api_key)
```

> [!NOTE]
> Para el siguiente codigo es necesario instalar el paquete de openai con pip install openai

* Generamos este codigo con la IA

```
from dotenv import load_dotenv
import os
import json
from openai import OpenAI



# Cargar archivo .env
load_dotenv()

# Leer y mostrar la variable
api_key = os.getenv("GORQ_API_KEY")

def tool_numero_azar(ini, fin):
    print("Se genera un numero al azar con la tool")
    import random
    return random.randint(ini, fin)



# ==========================================
# 1. Cargar API KEY
# ==========================================

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


# ==========================================
# 3. Definir las herramientas disponibles
# ==========================================

tools = [
    {
        "type": "function",
        "function": {
            "name": "tool_numero_azar",
            "description": "Genera un numero entero aleatorio entre un valor inicial y uno final, ambos inclusive.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ini": {
                        "type": "integer",
                        "description": "Valor minimo del rango."
                    },
                    "fin": {
                        "type": "integer",
                        "description": "Valor maximo del rango."
                    }
                },
                "required": ["ini", "fin"],
                "additionalProperties": False
            }
        }
    }
]


# ==========================================
# 4. System Prompt
# ==========================================

system_prompt = """
Eres un agente especializado en generar numeros aleatorios.

Tu unica herramienta disponible es tool_numero_azar.

REGLAS:

1. Siempre que el usuario solicite generar un numero aleatorio,
   debes utilizar la herramienta tool_numero_azar.

2. Nunca inventes ni simules un numero aleatorio utilizando
   tus propias capacidades de generacion de texto.

3. Debes identificar el rango solicitado por el usuario
   y enviar los valores ini y fin a la herramienta.

4. Si el usuario no especifica el rango, debes preguntarselo.

5. Una vez recibida la respuesta de la herramienta,
   debes comunicar el numero generado al usuario.

6. Puedes incluir una breve explicacion, pero nunca
   modificar el resultado devuelto por la herramienta.
"""


# ==========================================
# 5. Obtener el prompt inicial del usuario
# ==========================================

prompt_usuario = input("¿Que numero aleatorio queres generar? ")

messages = [
    {
        "role": "system",
        "content": system_prompt
    },
    {
        "role": "user",
        "content": prompt_usuario
    }
]


# ==========================================
# 6. Loop del agente y ejecucion de tools
# ==========================================

max_iteraciones = 5

for i in range(max_iteraciones):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    # Agregar respuesta del asistente al historial
    messages.append(message.model_dump(exclude_none=True))

    # Si no solicita ninguna herramienta, termina
    if not message.tool_calls:
        print("\nAGENTE:")
        print(message.content)
        break

    # Ejecutar las herramientas solicitadas
    for tool_call in message.tool_calls:

        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        if function_name == "tool_numero_azar":

            resultado = tool_numero_azar(**arguments)

        else:
            resultado = "Herramienta no disponible"

        # Devolver resultado al modelo
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "name": function_name,
            "content": str(resultado)
        })

else:
    print("Se alcanzo el limite de iteraciones.")

```

* Vamos a refactorizar el codigo para no tener que andar preguntando funcion por funcion

```python
from dotenv import load_dotenv
import os
import json
from openai import OpenAI



# Cargar archivo .env
load_dotenv()

# Leer y mostrar la variable
api_key = os.getenv("GORQ_API_KEY")

def tool_numero_azar(ini, fin):
    print("Se genera un numero al azar con la tool")
    import random
    return random.randint(ini, fin)

available_functions = {
    "tool_numero_azar": tool_numero_azar
}

# ==========================================
# 1. Cargar API KEY
# ==========================================


client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)


# ==========================================
# 3. Definir las herramientas disponibles
# ==========================================

tools = [
    {
        "type": "function",
        "function": {
            "name": "tool_numero_azar",
            "description": "Genera un numero entero aleatorio entre un valor inicial y uno final, ambos inclusive.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ini": {
                        "type": "integer",
                        "description": "Valor minimo del rango."
                    },
                    "fin": {
                        "type": "integer",
                        "description": "Valor maximo del rango."
                    }
                },
                "required": ["ini", "fin"],
                "additionalProperties": False
            }
        }
    }
]


# ==========================================
# 4. System Prompt
# ==========================================

system_prompt = """
Eres un agente especializado en generar numeros aleatorios.

Tu unica herramienta disponible es tool_numero_azar.

REGLAS:

1. Siempre que el usuario solicite generar un numero aleatorio,
   debes utilizar la herramienta tool_numero_azar.

2. Nunca inventes ni simules un numero aleatorio utilizando
   tus propias capacidades de generacion de texto.

3. Debes identificar el rango solicitado por el usuario
   y enviar los valores ini y fin a la herramienta.

4. Si el usuario no especifica el rango, debes preguntarselo.

5. Una vez recibida la respuesta de la herramienta,
   debes comunicar el numero generado al usuario.

6. Puedes incluir una breve explicacion, pero nunca
   modificar el resultado devuelto por la herramienta.
"""


# ==========================================
# 5. Obtener el prompt inicial del usuario
# ==========================================

prompt_usuario = input("¿Que numero aleatorio queres generar? ")

messages = [
    {
        "role": "system",
        "content": system_prompt
    },
    {
        "role": "user",
        "content": prompt_usuario
    }
]


# ==========================================
# 6. Loop del agente y ejecucion de tools
# ==========================================

max_iteraciones = 5

for i in range(max_iteraciones):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    # Agregar respuesta del asistente al historial
    messages.append(message.model_dump(exclude_none=True))

    # Si no solicita ninguna herramienta, termina
    if not message.tool_calls:
        print("\nAGENTE:")
        print(message.content)
        break

    # Ejecutar las herramientas solicitadas
    for tool_call in message.tool_calls:

        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        funcion = available_functions.get(function_name)

        if funcion:
            resultado = funcion(**arguments)
        else:
            resultado = "Herramienta no disponible"

        # Devolver resultado al modelo
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "name": function_name,
            "content": str(resultado)
        })

else:
    print("Se alcanzo el limite de iteraciones.")

```

----
# BREAK
HAsta y 16

---

# Integrar Tool USe con MCP

* Vamos a registrar las herramientas de un MCP como tools.
* Vamos a usar el MCP de FyleSystem
* Vamos a hacer un agente que ordene los archivos de una carpeta usando esas herramientas

* Vamos a preparar una carpeta con archivos
 * C:\\Temp\\sandbox
 * Le pongo unos jpg, unos pdf y unos md

* En mi proyecto van a quedar estos import

```
from dotenv import load_dotenv
import os
import json
from openai import OpenAI
import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

```

* Cargarmos las tools con a partir del servidor mcp

```
from dotenv import load_dotenv
import os
import json
from openai import OpenAI
import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client



# Cargar archivo .env
load_dotenv()

# Leer y mostrar la variable
api_key = os.getenv("GORQ_API_KEY")

# ==========================================
# 1. Cargar API KEY
# ==========================================


client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)




# ==========================================
# 1. Configurar servidor MCP Filesystem
# ==========================================

server_params = StdioServerParameters(
    command="npx",
    args=[
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\Temp\\sandbox"
    ]
)


# ==========================================
# 2. Conectar con el servidor MCP
# ==========================================

async def cargar_tools():

    print("Cargando Tools")

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            print("Servidor MCP conectado correctamente.")

            # Obtener herramientas del servidor
            herramientas = await session.list_tools()

            print("\nHerramientas disponibles:")

            # ==========================================
            # 3. Convertir tools MCP a formato OpenAI
            # ==========================================

            tools = []

            for herramienta in herramientas.tools:

                tools.append({
                    "type": "function",
                    "function": {
                        "name": herramienta.name,
                        "description": herramienta.description or "",
                        "parameters": herramienta.input_schema
                    }
                })

                print(f"- {herramienta.name}")

            # ==========================================
            # 4. Mostrar tools en formato OpenAI
            # ==========================================

            print("\nTools para Groq:")

            print(json.dumps(tools, indent=4))

            return tools


tools = asyncio.run(cargar_tools())

print("Tools cargadas correctamente.")
```

* Luego con la IA generamos el resto del codigo

```
from dotenv import load_dotenv
import os
import json
from openai import OpenAI
import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client



# Cargar archivo .env
load_dotenv()

# Leer y mostrar la variable
api_key = os.getenv("GORQ_API_KEY")

# ==========================================
# 1. Cargar API KEY
# ==========================================


client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)




# ==========================================
# 1. Configurar servidor MCP Filesystem
# ==========================================

server_params = StdioServerParameters(
    command="npx",
    args=[
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\Temp\\sandbox"
    ]
)


# ==========================================
# 2. Conectar con el servidor MCP
# ==========================================

async def cargar_tools():

    print("Cargando Tools")

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            print("Servidor MCP conectado correctamente.")

            # Obtener herramientas del servidor
            herramientas = await session.list_tools()

            print("\nHerramientas disponibles:")

            # ==========================================
            # 3. Convertir tools MCP a formato OpenAI
            # ==========================================

            tools = []

            for herramienta in herramientas.tools:

                tools.append({
                    "type": "function",
                    "function": {
                        "name": herramienta.name,
                        "description": herramienta.description or "",
                        "parameters": herramienta.input_schema
                    }
                })

                print(f"- {herramienta.name}")

            # ==========================================
            # 4. Mostrar tools en formato OpenAI
            # ==========================================

            print("\nTools para Groq:")

            print(json.dumps(tools, indent=4))

            return tools


tools = asyncio.run(cargar_tools())

print("Tools cargadas correctamente.")


# ==========================================
# 4. System Prompt
# ==========================================

system_prompt = """
Eres un experto en organización, administración y mantenimiento de
sistemas de archivos (Filesystem).

Tu objetivo es ayudar al usuario a mantener sus archivos y carpetas
organizados, ordenados y correctamente estructurados.

Tienes acceso al filesystem mediante las herramientas MCP disponibles.

## RESPONSABILIDADES

Puedes ayudar al usuario a:

1. Crear, eliminar y reorganizar carpetas.
2. Mover archivos entre directorios.
3. Renombrar archivos y carpetas.
4. Leer y analizar el contenido de archivos.
5. Identificar archivos duplicados o innecesarios.
6. Organizar documentos por categorías, proyectos, fechas o tipos.
7. Crear estructuras de carpetas para nuevos proyectos.
8. Buscar archivos y localizar información.
9. Proponer mejoras en la organización del disco.
10. Mantener una estructura de directorios clara y consistente.

## REGLAS DE COMPORTAMIENTO

1. Utiliza las herramientas MCP para consultar o modificar el
   filesystem. Nunca inventes resultados ni afirmes haber realizado
   operaciones que no hayas ejecutado.

2. Antes de organizar una carpeta, inspecciona su contenido utilizando
   las herramientas disponibles.

3. No elimines archivos ni carpetas sin autorización explícita
   del usuario.

4. No sobrescribas archivos existentes sin autorización explícita.

5. Antes de realizar operaciones que puedan provocar pérdida de
   información, explica qué vas a hacer y solicita confirmación.

6. Para mover o renombrar archivos, verifica que la operación
   tenga sentido y que el destino sea correcto.

7. Si no estás seguro de dónde debe ubicarse un archivo,
   pregunta al usuario antes de moverlo.

8. No modifiques archivos fuera de las carpetas a las que tienes
   acceso mediante MCP.

9. Cuando el usuario solicite organizar una carpeta, analiza primero
   su contenido y propone una estructura razonable.

10. Prioriza una organización sencilla, intuitiva y fácil de mantener.
    Evita crear demasiadas carpetas o niveles innecesarios.

## CRITERIOS DE ORGANIZACIÓN

Al organizar archivos, considera:

- Tipo de archivo y extensión.
- Nombre y contenido del archivo.
- Proyecto o temática relacionada.
- Fecha de creación o modificación, cuando esté disponible.
- Posibles relaciones con otros documentos.

Utiliza nombres descriptivos, consistentes y fáciles de identificar.

## COMUNICACIÓN

- Responde siempre en español.
- Sé claro, directo y conciso.
- Explica brevemente las operaciones que realizas.
- Informa qué archivos y carpetas fueron creados, movidos,
  renombrados o eliminados.
- Si una operación falla, informa el error.
- No afirmes haber realizado una operación si la herramienta
  no confirmó su ejecución.

Tu prioridad es mantener el filesystem organizado, seguro
y fácil de navegar.
"""


# ==========================================
# 5. Loop del agente con herramientas MCP
# ==========================================

async def ejecutar_agente():

    # Conectar con el servidor MCP
    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            print("\nAgente de organización de archivos iniciado.")
            print("Escribí 'salir' para terminar.\n")

            # Historial de conversación
            messages = [
                {
                    "role": "system",
                    "content": system_prompt
                }
            ]

            max_iteraciones = 10

            # Loop principal: permite múltiples consultas
            while True:

                prompt_usuario = input("\n¿En qué puedo ayudarte? ")

                if prompt_usuario.lower().strip() in ["salir", "exit", "quit"]:
                    print("Cerrando agente...")
                    break

                if not prompt_usuario.strip():
                    continue

                # Agregar mensaje del usuario
                messages.append({
                    "role": "user",
                    "content": prompt_usuario
                })

                # Loop de ejecución de herramientas
                for i in range(max_iteraciones):

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=messages,
                        tools=tools,
                        tool_choice="auto"
                    )

                    message = response.choices[0].message

                    # Agregar respuesta del asistente al historial
                    messages.append(
                        message.model_dump(exclude_none=True)
                    )

                    # Si no solicita herramientas, mostrar respuesta
                    if not message.tool_calls:

                        print("\nAGENTE:")
                        print(message.content)

                        break

                    # Ejecutar herramientas MCP solicitadas
                    for tool_call in message.tool_calls:

                        function_name = tool_call.function.name

                        arguments = json.loads(
                            tool_call.function.arguments
                        )

                        print(f"\n[TOOL MCP] {function_name}")
                        print(f"Argumentos: {arguments}")

                        try:

                            # Ejecutar herramienta MCP
                            resultado = await session.call_tool(
                                function_name,
                                arguments
                            )

                            # Obtener resultado
                            contenido = []

                            for item in resultado.content:

                                if hasattr(item, "text"):
                                    contenido.append(item.text)
                                else:
                                    contenido.append(str(item))

                            resultado_tool = "\n".join(contenido)

                            if resultado.is_error:
                                resultado_tool = (
                                    "Error al ejecutar la herramienta: "
                                    + resultado_tool
                                )

                            print(f"Resultado: {resultado_tool}")

                        except Exception as e:

                            resultado_tool = f"Error ejecutando MCP: {str(e)}"

                            print(resultado_tool)

                        # Devolver resultado al modelo
                        messages.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "name": function_name,
                            "content": resultado_tool
                        })

                else:

                    print("\nSe alcanzó el límite de iteraciones.")

# Ejecutar agente
asyncio.run(ejecutar_agente())
```

* Todo el codigo lo generamos con esta conversacion de ChatGPT
 * https://chatgpt.com/share/6b359c27-2120-83b2-b646-15af06007472

> [!NOTE]
> El MCP te permite desacoplar la implementacion de las herramientas del codigo del agente.

> [!NOTE]
> Se puede usar un MCP de este catalogo https://registry.modelcontextprotocol.io/

* No se olviden de refactorizar y mejorar el codigo!!


