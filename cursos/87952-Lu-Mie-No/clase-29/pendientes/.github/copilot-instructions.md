# Instrucciones para trabajar en este proyecto

## Contexto y estructura

`Pendientes` es una aplicación web cliente-servidor para administrar tareas, etiquetas y estados. Usa JavaScript (CommonJS en el servidor y JavaScript del navegador), Node.js y Express 4; persiste los datos en `data/todos.json`, sin base de datos ni servicios externos obligatorios. El proyecto requiere Node.js 18 o superior; en esta revisión se comprobó con Node.js 22.15.0 y npm 8.17.0.

- `server.js`: servidor Express, archivos estáticos, API REST y lectura/escritura del archivo de datos.
- `public/index.html`, `public/app.js`, `public/styles.css`: estructura, interacción con la API mediante `fetch` y estilos del frontend.
- `data/todos.json`: datos persistentes de usuario; no editar ni borrar para probar cambios.
- `package.json` y `package-lock.json`: dependencia Express y comandos. No hay estructura de tests ni configuración de build, lint o TypeScript.

Para cambiar una ruta, validación o persistencia, trabajar en `server.js`; para comportamiento visual o interacción, usar `public/`. Mantener coherentes los nombres de etiquetas de `server.js` con `public/app.js` y las opciones de `public/index.html`. La API incluye `GET/POST /api/todos`, `PATCH/DELETE /api/todos/:id`, `DELETE /api/todos?completed=true` y `GET /api/health`.

## Instalación, ejecución y validación

Ejecutar desde la raíz de esta carpeta:

1. Requisito obligatorio: Node.js 18+ y npm.
2. Instalar dependencias: `npm install`.
3. Iniciar: `npm start`; abrir `http://localhost:3000`.
4. Desarrollo con reinicio automático: `npm run dev`.

El puerto predeterminado es 3000; se puede configurar con `PORT=4000 npm start` (en PowerShell: `$env:PORT=4000; npm start`). La interfaz carga una fuente de Google Fonts; si no hay acceso a Internet, el resto de la aplicación usa fuentes de respaldo.

No hay scripts de test, build, lint o comprobación de tipos. No hay workflows de GitHub Actions ni otra configuración de CI/CD en esta carpeta. No inventar comandos de validación: tras cambios, comprobar al menos que el servidor inicia y que la página y las rutas afectadas responden. Para una comprobación de solo lectura: `curl http://localhost:3000/api/health` y `curl http://localhost:3000/api/todos`. No usar operaciones de escritura contra los datos existentes como parte de una prueba.

## Hallazgos de ejecución y límites

Comprobado: las dependencias locales resuelven (`express@4.22.3`); la aplicación respondió HTTP 200 y `/api/health` devolvió `status: "ok"` al iniciarse en un puerto alternativo. El intento en el puerto 3000 falló con `EADDRINUSE` porque ya estaba ocupado; elegir otro puerto con `PORT` es el workaround comprobado. No se ejecutaron tests (no están configurados).

## Reglas para agentes

Usa estas instrucciones como primera fuente y confía en los procedimientos documentados mientras no haya evidencia de que están incompletos o desactualizados. No vuelvas a explorar archivos sin necesidad; consulta los originales solo para detalles no cubiertos o contradicciones. Respeta los patrones existentes, ejecuta las validaciones disponibles antes de terminar y limita todos los cambios a esta carpeta y sus subdirectorios. No modifiques ni limpies `data/todos.json` sin autorización explícita.
