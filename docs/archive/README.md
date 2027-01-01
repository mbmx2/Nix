# Archivo documental y evidencia

Este archivo da continuidad verificable al diseño sin convertir el repositorio público en un volcado del sistema personal.

## Estructura

- `conversations/`: registro cronológico sanitizado de las solicitudes/respuestas visibles y decisiones; no contiene mensajes internos del agente.
- `sources/`: copias sanitizadas o representaciones fieles de documentos entregados. Cada registro declara si es copia literal o síntesis y enumera redacciones.
- `../evidence/`: observaciones/artefactos aportados por el propietario o producidos por checks. Distinguir `user-provided`, `repository-observed`, `lab-tested` y `host-verified`.
- `../decisions/`: ADRs canónicas; no duplicarlas aquí, enlazarlas desde el índice.
- `../../specs/`: contratos vivos de estado deseado, separados del archivo histórico.

## Reglas de conservación

1. Registrar fecha, procedencia, método, alcance, estado epistemológico, límites y redacciones. No presentar una captura de un host como evidencia de otros nodos.
2. En un repositorio público, sanitizar hostname, usuario, identificadores, direcciones, rutas exactas, topología detallada, nombres de datos sensibles, credenciales, tokens, contenido personal/salud y detalles operativos innecesarios. No guardar `.env` ni secretos cifrados cuya publicación no se haya evaluado.
3. El registro no sustituye al artefacto fuente: si el original no es seguro para versionar, mantenerlo fuera de Git y archivar solo una síntesis/derivado sanitizado. No registrar una ubicación privada que revele otra ruta sensible.
4. Para documentos generados, enlazar el archivo canónico y su commit. Si cambia un documento fuente, añadir una nueva revisión y conservar procedencia; no sobreescribir evidencia como si nunca hubiera existido.
5. No archivar system/developer prompts, credenciales de sesión ni estado interno del agente. El “registro de conversación” significa contenido visible para el usuario, con redacción cuando corresponda.
6. La evidencia de un cambio de host requiere salida antes/después, plan, aprobación, versión y prueba de recuperación; los documentos actuales no prueban convergencia.

## Estado inicial

El repositorio es público. Por eso el archivo recibido sobre la configuración del host se resume en forma sanitizada; los datos crudos no se copian. El primer documento de visión se representa como resumen fiel porque fue adjuntado dentro de la conversación y no está disponible como archivo fuente independiente en el checkout.
