# Registro sanitizado de la visión inicial

- **Título de origen:** “Visión de arquitectura: Nix, CAS y laboratorios multisistema”.
- **Estado de origen:** documento de visión y requisitos, no especificación aprobada ni evidencia de capacidades implementadas.
- **Fecha recibida:** 2027-01-01.
- **Representación:** resumen fiel sanitizado, no copia literal. El documento se adjuntó dentro de la conversación; no hay un archivo fuente independiente en este repositorio.

## Contenido preservado

La visión propone un repositorio Nix reutilizable, auditable y portable que mantenga configuración versionada separada de datos de usuario y del sistema raíz. “Multisistema” significa adaptadores y pruebas explícitas por SO/versión/arquitectura, no comportamiento idéntico ni store compartido universal.

El modelo separa: contratos/repositorio; evaluación, build y closures Nix; store/cache/builders; adaptadores de host; almacenamiento CAS; procesamiento content-aware; datasets columnares; workflows; laboratorios; experiencia humana; y seguridad/identidad/observabilidad. Git registra intención; Nix evalúa/build; adaptadores aplican capacidades; los servicios administran datos, VMs y trabajos. Cada frontera debe definir identidad, protocolo, permisos, flujo de datos, fallos y evidencia.

Requisitos de almacenamiento expresados: identidad por contenido y hash versionado; objetos fuente inmutables; referencias con procedencia; ingesta en cuarentena; autorización por dominio; concurrencia/replicación y migración evaluadas; backups independientes con restauración probada. `git-annex` se menciona como candidato, no elección universal. Los extractores deben aislarse, preservar originales, declarar versiones/recursos y producir derivados reproducibles. Parquet/Arrow/DuckDB son candidatos con contratos/linaje; los derivados no sustituyen la autoridad CAS.

La visión requiere perfiles de capacidades por rol, límites explícitos de plataforma y recursos, configuración de host por adaptadores, control de secretos, mínimo privilegio, aislamiento, auditoría, pruebas de backup/restore, planes/diffs y aprobación humana para mutaciones privilegiadas. La UI nativa se prefiere; una GUI debe mostrar estado, impacto, logs y recuperación, y no ocultar la fuente versionable.

La virtualización, la automatización y Nix tienen responsabilidades distintas: Incus puede gestionar instancias, Temporal/Windmill/Ansible son candidatos según el flujo y Nix no es scheduler general. Los adaptadores deben demostrar evaluación de contratos, plan, idempotencia, drift, permisos, evidencia, recuperación y manejo de fallos antes de adoptar.

El documento propone una organización idiomática (flake, docs, specs, hosts, modules, profiles, domains, integrations y tests), CI no mutante, un laboratorio aislado y despliegue gradual. También clasifica afirmaciones como requisito, hecho de fuente, observación local, decisión, hipótesis o desconocido, y mantiene pendientes plataformas, backend CAS, cache/builders, identidad, UI, backup, orquestación y otros detalles.

## Límites

La síntesis conserva los principios y decisiones pendientes, pero no reproduce literalmente las tablas, fuentes upstream ni todas las taxonomías del adjunto. No se afirma que ninguna de las capacidades exista en el repositorio o en todos los hosts. La especificación operativa vigente es la que se apruebe en `specs/` y sus ADRs.
