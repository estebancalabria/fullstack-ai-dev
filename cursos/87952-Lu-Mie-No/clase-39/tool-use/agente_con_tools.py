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
