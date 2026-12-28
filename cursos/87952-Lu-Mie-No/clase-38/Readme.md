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
def sumar(a, b):
    """Suma dos números y devuelve el resultado."""
    return a + b

#Herramienta para multiplicar dos numeros
@server.tool()
def multiplicar(a, b):
    """Multiplica dos números y devuelve el resultado."""
    return a * b

server.start()
```
