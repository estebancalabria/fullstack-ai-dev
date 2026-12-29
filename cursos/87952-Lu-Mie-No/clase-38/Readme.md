# Clase 38 - 28 de diciembre del 2026

# Repaso

* Cyberseguridad
  * Validacion de prompt
  * Modelos para validacion de prompts
    * meta-llama/llama-prompt-guard-2-22m
      * Devuelve un valor entre 0 y 1 cuano seguro el prompt\
* MCP
  * Creacion de un servidor MCP
    * Parece Sencillo
    * Creaba nombres y apellidos falsos con faker
  * Consumimos el serviro MCP desde VSCode
    * El servidor MCP que creamos
    * Consumimos el servidor MCP de SQLITE
    * Creamos una base de datos el VSCode utilizando ambos MCP + Agente de Githuh Copilot

# Novedades

* Todas alarmantes
  * Sam Altman prepara un buker para el juicio final
    * https://x.com/BernieSanders/status/2137267151421767708?s=48
  * Posible Chernobyl de IA
    * #Mundo | Científico renunció a Google y advirtió sobre un posible 'Chernóbil de la IA': "Un incidente grande"
* Juego de Trapitos
  * Desarollado con Claude Code
  * https://www.trapitos.xyz/
     
# Crear y Consumir servidor MCP

* La clase pasada consumimos un servidor MCP desde VSCode
* Ahora vamos a ver como consumir (comunicarnos con) un servidor MCP desde python

* Abrir una carpeta vacia en VSCode

* Instalar las librerias de python para hacer servidor mcp

```
pip install mcp
```

> [!NOTE]
> Lo instalo global porque es una libereria que podemos utilizar en varios proyectos

* Codigo del servidor
 
```python
from mcp.server import MCPServer

server = MCPServer("Calculadora")

#herramienta para sumar dos numeros
@server.tool()
def sumar(a: int, b : int):
    """Suma dos números y devuelve el resultado."""
    return a + b

#Herramienta para multiplicar dos numeros
@server.tool()
def multiplicar(a: int, b: int):
    """Multiplica dos números y devuelve el resultado."""
    return a * b

server.start()
```

* Probamos el servidor
```
python mcp-server.py
```

* Vamos a armar un archivo de configuracion para el cliente (en este caso el cliente lo hacemos nosotors)

```json
{
    "servers" : {
        "Calculadora": {
            "command": "python",
            "args": ["mcp-server.py"]
        }
    }
}
```

* Creamos el cliente

* Primero, leemos el archivo de configuracion

```
import asyncio
import json 
import sys

from pathlib import Path

config = json.loads(Path("mcp-config.json").read_text())

print("Configuracion Encontrada")
print(config)
```

* Segundo, vamos a inciar el servidor mcp desde el client

```
import asyncio
import json 
import sys

from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

## Leemos el archivo de configuracion
config = json.loads(Path("mcp-config.json").read_text())

print("Configuracion Encontrada")
print(config)

# Obtenemos la configuracion del servidor "Calculadora"
server_config = config["servers"]["Calculadora"]
print("Configuracion del servidor Calculadora:")
print(server_config)

server_params = StdioServerParameters(
    command=server_config["command"],
    args=server_config["args"]
) 

async def main():
  print("Ejecutando cliente...")
  async with stdio_client(server_params) as client:
    # Aquí puedes interactuar con el cliente
    print("Cliente ejecutándose...")


asyncio.run(main())
```

* Deberia mostrar

```
>python mcp-client.py
Configuracion Encontrada
{'servers': {'Calculadora': {'command': 'python', 'args': ['mcp-server.py']}}}
Configuracion del servidor Calculadora:
{'command': 'python', 'args': ['mcp-server.py']}
Ejecutando cliente...
Cliente ejecutándose...
```

* Vamos a conectarnis con el Servidor MCP y listar las herramientas

```python
import asyncio
import json 
import sys

from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

## Leemos el archivo de configuracion
config = json.loads(Path("mcp-config.json").read_text())

print("Configuracion Encontrada")
print(config)

# Obtenemos la configuracion del servidor "Calculadora"
server_config = config["servers"]["Calculadora"]
print("Configuracion del servidor Calculadora:")
print(server_config)

server_params = StdioServerParameters(
    command=server_config["command"],
    args=server_config["args"]
) 

async def main():
  print("Ejecutando cliente...")
  async with stdio_client(server_params) as (read, write):
    # Aquí puedes interactuar con el cliente
    print("Cliente ejecutándose...")
    print("Iniciando sesion...")
    
    async with ClientSession(read, write) as session:
        print("Sesion inicando session con Servidor MCP...")

        await session.initialize()
        print("Sesion iniciada correctamente.")

        print("Listando herramienta")
        herramientas = await session.list_tools()
        for herramienta in herramientas.tools:
            print(f"{herramienta.name} - {herramienta.description}")

asyncio.run(main())
```

* Deberia mostrar

```
>python mcp-client.py
Configuracion Encontrada
{'servers': {'Calculadora': {'command': 'python', 'args': ['mcp-server.py']}}}
Configuracion del servidor Calculadora:
{'command': 'python', 'args': ['mcp-server.py']}
Ejecutando cliente...
Cliente ejecutándose...
Iniciando sesion...
Sesion inicando session con Servidor MCP...
Sesion iniciada correctamente.
Listando herramienta
sumar - Suma dos números y devuelve el resultado.
multiplicar - Multiplica dos números y devuelve el resultado.
```

* Ahora llamamos a una herramienta

```python
import asyncio
import json 
import sys

from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

## Leemos el archivo de configuracion
config = json.loads(Path("mcp-config.json").read_text())

print("Configuracion Encontrada")
print(config)

# Obtenemos la configuracion del servidor "Calculadora"
server_config = config["servers"]["Calculadora"]
print("Configuracion del servidor Calculadora:")
print(server_config)

server_params = StdioServerParameters(
    command=server_config["command"],
    args=server_config["args"]
) 

async def main():
  print("Ejecutando cliente...")
  async with stdio_client(server_params) as (read, write):
    # Aquí puedes interactuar con el cliente
    print("Cliente ejecutándose...")
    print("Iniciando sesion...")
    
    async with ClientSession(read, write) as session:
        print("Sesion inicando session con Servidor MCP...")

        await session.initialize()
        print("Sesion iniciada correctamente.")

        print("Listando herramienta")
        herramientas = await session.list_tools()
        for herramienta in herramientas.tools:
            print(f"{herramienta.name} - {herramienta.description}")
            #Mostrar los parámetros de la herramienta
            for nombre, parametro in herramienta.input_schema.get("properties", {}).items():
                print(f"  {nombre} - {parametro.get('type', 'sin tipo')} - {parametro.get('description', 'sin descripción')}")

        #Vamos a llamar a la herramienta para sumar dos números
        print("Llamando a la herramienta sumar...")
        resultado = await session.call_tool(
            "sumar",
            {"a": 5, "b": 3}
        )

        # Mostrar el resultado mas lindo
        print("Resultado de la herramienta sumar: ( 5 + 3)")
        for contenido in resultado.content:
            print(f"  {contenido.text}")



asyncio.run(main())
```

* Deberia Mostrar

```
>python mcp-client.py
Configuracion Encontrada
{'servers': {'Calculadora': {'command': 'python', 'args': ['mcp-server.py']}}}
Configuracion del servidor Calculadora:
{'command': 'python', 'args': ['mcp-server.py']}
Ejecutando cliente...
Cliente ejecutándose...
Iniciando sesion...
Sesion inicando session con Servidor MCP...
Sesion iniciada correctamente.
Listando herramienta
sumar - Suma dos números y devuelve el resultado.
  a - integer - sin descripción
  b - integer - sin descripción
multiplicar - Multiplica dos números y devuelve el resultado.
  a - integer - sin descripción
  b - integer - sin descripción
Llamando a la herramienta sumar...
Resultado de la herramienta sumar:
  8
```

---
# Break
Hasta y 45
---

# MCP contra Server Externo

* Esta vez el Servidor MCP esta subido al repositorio de paqueres de NPM
  
* Verifiquemos el servidor externo
```
npm view @modelcontextprotocol/server-filesystem version
```

* Creamos un nuevo json

```
{
    "servers" : {
        "FyleSystem": {
            "command": "npx",
            "args": [
                "-y",
                "@modelcontextprotocol/server-filesystem",
                "C:\\Temp"
            ]
        }
    }
}
```

* Copiar el codigo que teniamos antes

```
``
