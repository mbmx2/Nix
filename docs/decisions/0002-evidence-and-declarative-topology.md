# ADR 0002: evidencia y topología declarativa

- **Estado:** requisitos del propietario aceptados; mecanismos de validación por implementar.
- **Fecha:** 2027-01-01.
- **Contexto:** el sistema debe ser eficiente, seguro, confiable, transparente y útil para aprender. El diseño no debe darse por correcto porque “se siente bien”; debe contrastarse con fuentes primarias y evidencia del entorno.

## Decisiones

1. Clasificar afirmaciones como requisito, hecho de fuente, observación, decisión, hipótesis o desconocido. Una fuente primaria se registra con versión/revisión, fecha, límite y afirmación exacta; una observación lleva método y alcance.
2. Para cada plano, declarar el estado deseado y el observado por separado. Lo no medido es `unknown`; no se presenta como seguro, compatible, cerrado o convergido.
3. Declarar la topología, incluyendo puertos: abiertos requeridos, disponibles pero cerrados, obligatoriamente cerrados; además protocolo, dirección, finalidad, dueño, alcance, estado observado y evidencia. Un contrato incompleto no prueba que los demás puertos estén cerrados.
4. Todo software del proyecto se instala/gestiona por ciclo de vida declarativo Nix o workload Incus; excepciones de bootstrap deben ser pequeñas, justificadas y documentadas. La preferencia por UI nativa y fallback WebUI Incus se mantiene, con controles de acceso acordes a exposición/datos.
5. Mantener aprendizaje y eficiencia dentro del criterio de aceptación: cada integración explica conceptos, uso, verificación, fallos, recuperación y límites. Usar el estándar/mecanismo upstream aplicable y un contrato por dominio, no una abstracción artesanal universal.
6. Si una fuente no puede consultarse o la evidencia local no está disponible, pedir verificación al propietario o dejar la decisión bloqueada/propuesta. No reemplazar incertidumbre por confianza del agente.

## Consecuencias

- La política de red entrante `deny` en `specs/network-policy.json` es un objetivo preliminar; no refleja el firewall actual.
- El reporte recibido no permitió enumerar puertos porque falló el mecanismo de observación. No se listan ni habilitan puertos hasta tener inventario fiable y decidir servicios.
- Los schemas iniciales son Draft 2020-12, pero no se declararán validados hasta pasar un validador real y checks de referencias/casos negativos.
- Los documentos distinguen evidencia aportada por usuario de verificaciones en CI, laboratorio y host.
