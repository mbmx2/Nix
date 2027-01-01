# Método de ingeniería y evidencia

**Estado:** requisito de proceso para revisar y evolucionar el diseño.

## Clasificación de afirmaciones

Cada afirmación que afecte compatibilidad, seguridad, operación o estado se etiqueta en la documentación o evidencia con una categoría:

- **R — Requisito:** pedido del propietario; acredita intención, no viabilidad ni implementación.
- **F — Hecho de fuente:** afirmación acotada con documentación primaria, versión/revisión, fecha de consulta y límite de aplicabilidad.
- **O — Observación:** salida reproducible de un repositorio, host o laboratorio identificado de forma segura, con método, fecha y artefacto. No se generaliza a otros nodos.
- **D — Decisión:** opción aprobada, responsable, alternativas y consecuencias.
- **H — Hipótesis:** candidato por evaluar; no se presenta como capacidad disponible.
- **U — Desconocido:** falta dato, con método/responsable para verificarlo. No se rellena con supuestos.

Una matriz de soporte cita la combinación exacta de SO, versión, arquitectura, herramienta y prueba. Las palabras “universal”, “seguro”, “compatible”, “determinista”, “idempotente” o “rollback probado” necesitan definición y evidencia del alcance al que se aplican.

## Selección técnica eficiente

1. Partir de capacidades y casos observables del host/lab; no instalar herramientas por taxonomía solamente.
2. Preferir interfaces y formatos mantenidos upstream. Antes de crear glue, verificar la interfaz nativa, su versión, límites y modos de evaluación/plan. Si se agrega glue, registrar por qué es necesario, su dueño, entradas/salidas, pruebas, fallos y costo de mantenimiento.
3. Comparar opciones por corrección, mantenimiento, recursos, seguridad, restauración y aprendizaje; usar pruebas pequeñas con criterios de salida. No inferir que más componentes producen más madurez.
4. Separar el modelo conceptual de los adaptadores ejecutables. Usar schemas por bounded context y referencias explícitas entre contratos; no inventar un mega-schema para todos los dominios.
5. Las pruebas deben detectar entradas inválidas y drift relevante, informar fallo explícitamente y no convertir errores en éxito aparente. Evaluación de config y CI no aplican cambios al host.

## Puertas de aceptación para una integración

- Fuente primaria y versión consultadas; si no está accesible, registrar el bloqueo y dejar la afirmación como `U`/`H`.
- Contrato con alcance, inputs/outputs, permisos, recursos, red, secretos, datos, estados de fallo y evidencia.
- Plan/diff legible; aprobación separada de ejecución cuando haya privilegios, exposición de red, pérdida de datos o destrucción.
- Prueba de evaluación y caso negativo; prueba de integración aislada cuando corresponda.
- Verificación de estado observado, logs y auditoría; backup/restauración o rollback probado según el efecto.
- Guía de aprendizaje/operación: qué hace, por qué existe, cómo inspeccionar, cómo diagnosticar y cuándo pedir ayuda.

## Red y puertos

El inventario distingue intención y observación. Cada entrada de `specs/network-policy.json` identifica protocolo/puerto/dirección, nodo o servicio, finalidad, responsable, alcance, estado deseado y estado observado. Estados deseados: `required-open`, `available-closed`, `must-remain-closed`; estado observado puede seguir `unknown` hasta que una herramienta fiable lo mida. Una lista incompleta nunca equivale a “todo lo demás está cerrado”. Reglas de firewall, listeners, rutas, DNS, redes virtuales y exposición se prueban por separado y se correlacionan con el contrato.

La evidencia recibida informó que el escaneo de sockets no pudo ejecutarse por falta de soporte `sock_diag`. Por eso no se publica una lista de puertos del host ni se afirma que la política deseada esté aplicada. La política entrante inicial `deny` es una **propuesta de diseño**, no una constatación ni una afirmación atribuida a una norma consultada.

## Aprendizaje y colaboración con herramientas

La documentación se organiza desde conceptos y tareas; cada pieza tiene objetivo, prerrequisitos, diagrama/contrato si agrega claridad, procedimiento seguro, verificación observable, salidas esperadas, fallos comunes, recuperación y límites. Mantener glosario y nombres estables para que una persona o un LLM pueda localizar contexto sin inferir secretos ni estado no documentado.

La explicación no sustituye la fuente primaria. Cada nota técnica relevante debe enlazar la referencia upstream y fijar revisión/tag cuando se tome una decisión ejecutable. Enlaces a ramas `main`, `master` o `latest` sirven para descubrir; no bastan como evidencia permanente.

## Fuentes consultadas durante esta revisión

| Fuente primaria | Qué respalda aquí | Estado y límite |
| --- | --- | --- |
| [JSON Schema — Specification](https://json-schema.org/specification) | El sitio upstream identifica 2020-12 como la versión actual y publica Core/Validation y metaschemas. | Consultado el 2027-01-01. Esto respalda el dialecto del contrato, no prueba que estos schemas ya pasen una implementación validadora. |
| [Nix manual — Remote Builds](https://github.com/NixOS/nix/blob/master/doc/manual/source/advanced-topics/distributed-builds.md) | Nix puede delegar builds; upstream documenta SSH, acceso y requisitos de confianza. | Consultado el 2027-01-01 en la página del manual upstream. No convierte builds en scheduler de jobs arbitrarios; fijar commit de Nix antes de una decisión ejecutable. |
| [Incus documentation source](https://github.com/lxc/incus/tree/main/doc) | Punto de entrada oficial a documentos de Incus. | Índice consultado; la documentación específica de redes, cuotas, auth y ciclo de vida aún debe verificarse por versión antes de implementar. |
| [NIST SP 800-41 Rev. 1](https://csrc.nist.gov/pubs/sp/800/41/r1/final) | Candidato de referencia para políticas de firewall. | No se pudo recuperar en esta revisión por resolución de nombre; no se atribuye aquí ninguna regla a NIST. |

Ninguna de estas fuentes prueba el estado de este host. Fuentes upstream son cambiantes: al aprobar un adaptador, registrar versión/tag/commit, afirmación exacta y prueba local correspondiente.
