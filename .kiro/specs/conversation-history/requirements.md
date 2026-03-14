# Documento de Requisitos

## Introducción

Esta feature agrega al agente AWS experto la capacidad de persistir el historial de conversación en un archivo JSON (`historial.json`). Cada interacción (pregunta del usuario + respuesta del agente) se registra con su timestamp. Al iniciar, el agente carga el historial previo y muestra un resumen al usuario.

## Glosario

- **Agente**: El agente Python basado en Strands Agents + Amazon Bedrock que actúa como experto en AWS.
- **Historial**: Colección ordenada de entradas de conversación persistidas en disco.
- **Entrada**: Registro individual compuesto por timestamp, pregunta del usuario y respuesta del agente.
- **Gestor_de_Historial**: Componente responsable de cargar, guardar y resumir el historial de conversación.
- **historial.json**: Archivo JSON en el directorio raíz del proyecto donde se persiste el historial.

---

## Requisitos

### Requisito 1: Persistencia de entradas de conversación

**User Story:** Como usuario del agente AWS, quiero que cada pregunta y respuesta quede guardada en un archivo, para poder revisar conversaciones anteriores.

#### Criterios de Aceptación

1. WHEN el usuario envía una pregunta y el Agente produce una respuesta, THE Gestor_de_Historial SHALL guardar una entrada en `historial.json` que contenga el timestamp ISO 8601, la pregunta del usuario y la respuesta del agente.
2. THE Gestor_de_Historial SHALL escribir el archivo `historial.json` en formato JSON con codificación UTF-8 y sangría de 2 espacios.
3. IF el archivo `historial.json` no existe al momento de guardar, THEN THE Gestor_de_Historial SHALL crear el archivo antes de escribir la primera entrada.
4. IF ocurre un error de escritura en disco, THEN THE Gestor_de_Historial SHALL registrar el error en la salida estándar de errores y continuar la ejecución del Agente sin interrumpir la conversación.

---

### Requisito 2: Carga del historial al iniciar

**User Story:** Como usuario del agente AWS, quiero que el agente cargue el historial existente al arrancar, para saber qué conversaciones previas existen.

#### Criterios de Aceptación

1. WHEN el Agente inicia, THE Gestor_de_Historial SHALL intentar cargar el archivo `historial.json` desde el directorio de trabajo actual.
2. IF el archivo `historial.json` no existe al iniciar, THEN THE Gestor_de_Historial SHALL inicializar el historial como una lista vacía sin producir un error.
3. IF el archivo `historial.json` existe pero contiene JSON inválido, THEN THE Gestor_de_Historial SHALL registrar una advertencia en la salida estándar de errores, inicializar el historial como una lista vacía y continuar la ejecución del Agente.

---

### Requisito 3: Resumen del historial al iniciar

**User Story:** Como usuario del agente AWS, quiero ver un resumen del historial previo al iniciar el agente, para saber cuántas conversaciones tengo registradas y cuándo fue la última.

#### Criterios de Aceptación

1. WHEN el Agente inicia y el historial contiene al menos una entrada, THE Agente SHALL mostrar en la consola el número total de entradas cargadas y el timestamp de la entrada más reciente.
2. WHEN el Agente inicia y el historial está vacío, THE Agente SHALL mostrar en la consola un mensaje indicando que no hay conversaciones previas registradas.
3. THE Agente SHALL mostrar el resumen del historial antes de presentar el prompt de entrada al usuario.

---

### Requisito 4: Integridad y formato del archivo historial.json

**User Story:** Como desarrollador, quiero que el archivo `historial.json` tenga un formato consistente y legible, para poder procesarlo con otras herramientas.

#### Criterios de Aceptación

1. THE Gestor_de_Historial SHALL estructurar `historial.json` como un array JSON donde cada elemento es un objeto con los campos `timestamp` (string ISO 8601), `pregunta` (string) y `respuesta` (string).
2. THE Gestor_de_Historial SHALL preservar todas las entradas previas al agregar una nueva entrada; no SHALL sobrescribir entradas existentes.
3. FOR ALL entradas válidas en `historial.json`, cargar el archivo y volver a guardarlo sin modificaciones SHALL producir un archivo equivalente (propiedad de round-trip).
