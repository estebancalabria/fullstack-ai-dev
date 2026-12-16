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
