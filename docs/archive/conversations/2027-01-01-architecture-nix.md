# Registro de conversación: arquitectura Nix e integración del sistema

- **Fecha:** 2027-01-01.
- **Estado:** registro cronológico sanitizado, no transcripción literal.
- **Alcance:** intercambios visibles entre el propietario y el asistente; adjuntos y evidencia se registran por separado.

## Intercambios relevantes

1. El propietario compartió una visión de Nix, CAS/content-aware, almacenamiento columnar, laboratorios multisistema, seguridad, automatización, UIs y recuperación; preguntó por la viabilidad de una capa desacoplada para hosts, VMs y clientes. La respuesta concluyó que es viable mediante closures/caches, adaptadores y servicios con contratos, pero no como un store universal ni con paridad automática entre SOs.
2. El propietario preguntó qué configuración debe vivir en Nix y qué pertenece a storage, recursos y virtualización. La respuesta separó composición/build Nix, adaptadores del host, contratos de datos, control de VMs y orquestación.
3. Se constató que el repo `mbmx2/Nix` estaba vacío. El propietario eligió convertir primero la visión en una especificación acotada y señaló Arch Linux y EndeavourOS como primeros entornos de interés.
4. Se agregaron un alcance inicial y una ADR; ambos se revisaron luego porque el propietario aclaró que el objetivo es una arquitectura madura/integral, no una prueba mínima seguida de abandono.
5. El propietario pidió archivar conversaciones/documentos/evidencia y contratos de estado deseado. También aclaró que la evidencia del host sirve para dimensionar el nivel de integración Nix, no para autorizar cambios en ese sistema.
6. Requisitos expresados: Nix como fuente de verdad de lo relacionado con Nix; gestión declarativa con el mínimo de glue artesanal; interfaces nativas primero; WebUI solo como fallback y administrada desde Incus, no Docker; nodos/cluster, labs efímeros con trazabilidad; integración de CAS, content-aware y columnar; compatibilidad basada en adaptadores y evidencia.
7. Para el repo público, el propietario aprobó archivar la evidencia del sistema en forma sanitizada, omitiendo identificadores, rutas concretas y detalles sensibles.

## Estado resultante

- Requisitos y límites se documentan en `docs/architecture/scope.md` y `docs/decisions/0001-initial-platform-scope.md`.
- La visión entregada se resume en `docs/archive/sources/vision-arquitectura-nix-cas-multisistema.md`.
- La evidencia de host se resume en `docs/evidence/2027-01-01/host-baseline.md`.
- El contrato propuesto está en `specs/desired-state.json`; los schemas están en `specs/schemas/`.
- No se ejecutó ni se autorizó cambio alguno en el host personal.

## Pendientes

Inventariar cada nodo/arquitectura de manera consentida; aprobar el modelo de perfiles y adaptadores; decidir políticas de datos, backup, identidad, WebUI, cache/build remotos, límites Incus y aceptación; verificar el repositorio/CI y crear pruebas de evaluación de contratos.
