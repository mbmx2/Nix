# Alcance arquitectónico

**Estado:** propuesta de arquitectura integral; aún no certifica implementación ni soporte.
**Contexto de referencia:** equipo personal con Arch Linux y EndeavourOS, según la evidencia aportada por el propietario. Esta revisión solo modifica el repositorio; no ejecuta ni autoriza cambios en ese host.

## Propósito

`mbmx2/Nix` es la fuente de verdad versionada de los artefactos Nix y de los contratos declarativos que coordinan sus integraciones: flakes/lock, paquetes, módulos, perfiles, composición por nodo, políticas, schemas, pruebas y evidencia. Nix debe aportar closures reproducibles y configuración componible; no se presume que sustituya a los gestores de ciclo de vida de datos, servicios o infraestructura.

La meta no es un MVP desechable: es una plataforma mantenible que integre el equipo personal, laboratorios efímeros y, con adaptadores probados, nodos y clusters Linux heterogéneos. El trabajo se entrega por etapas con aceptación, plan, autorización y evidencia; secuenciarlo reduce riesgo, no recorta la arquitectura objetivo.

## Planos y fuentes de verdad

| Plano | Intención versionada aquí | Responsable de ejecución |
| --- | --- | --- |
| Nix | Flakes/lock, paquetes, perfiles, módulos, parámetros de build y adaptadores | Nix, Home Manager y el adaptador de plataforma correspondiente |
| Inventario/capacidad | SO, arquitectura, roles, recursos disponibles y capacidades declaradas, sin credenciales | Contrato de nodo; los hechos observados se evidencian aparte |
| Datos | Contratos CAS, ingesta, extracción content-aware, datasets columnares, linaje, retención y backup | Servicios/backend elegido; Nix los empaqueta/configura pero no es el almacén de datos |
| Virtualización | Especificaciones de VM/contenedor, perfiles, recursos, redes y ciclo de vida | Incus, con cambios declarativos y aprobación apropiada |
| Red | Nodos, segmentos, rutas, interfaces, flujos y puertos con estado deseado y observado | Adaptador de host/firewall/Incus; el inventario no asume que un puerto esté escuchando o cerrado |
| Interfaz | Preferencia de UI nativa, fallback web, límites de exposición y autenticación | Adaptador/UI del servicio ejecutado en el host o en una instancia Incus |
| Automatización | Workflows, aprobaciones, reintentos, concurrencia, plan/diff y evidencia | Orquestador/adaptadores; no convertir un script imperativo en “declarativo” por estar en Nix |
| Confianza/recuperación | Referencias a identidad, secretos, políticas, logs, backups y ensayos de restore | Sistema anfitrión y servicios especializados; valores secretos nunca en Git |

El repositorio representa la intención y los contratos. El estado observado de un host no se infiere de una flake, y `nix flake check` no demuestra que un servicio, un backup, una regla de firewall o una VM convergieron correctamente.

## Requisitos de integración

1. **Nix como capa declarativa completa, no solo instalador:** fijar inputs; componer capacidades y perfiles; describir configuraciones Nix por plataforma; habilitar checks, builds reproducibles, inventario de nodos, cache/builders y activación controlada cuando cada adaptador lo soporte. Todo software instalado como parte del proyecto debe tener ciclo de vida declarativo por Nix o por un workload Incus declarado. Prerrequisitos de bootstrap fuera de esos gestores deben ser mínimos, explícitos y documentados como excepciones.
2. **Perfiles conscientes de capacidad:** declarar perfiles base pequeños y capacidades optativas; CPU, RAM, almacenamiento, aceleración y concurrencia son por nodo/workload. Construcción remota puede delegar builds Nix bajo la frontera de confianza configurada; no ejecuta cualquier trabajo ni comparte recursos automáticamente.
3. **Storage sin confusión de autoridad:** mantener separados Nix store, objetos CAS, referencias/metadatos, derivados content-aware, datasets columnares y backups. Los objetos fuente son inmutables; las transformaciones conservan procedencia y versión; Parquet/Arrow y DuckDB siguen siendo elecciones sujetas a contratos y pruebas.
4. **Incus como requisito de virtualización para nuevos laboratorios:** las definiciones de workloads serán declarativas y limitadas por recursos; Docker no es el runtime objetivo para nuevos servicios/labs. Incus administra instancias, mientras Nix define imágenes/closures y configuración invitada cuando corresponda. La migración de cualquier servicio existente es una operación separada, con plan y aprobación.
5. **UI nativa primero:** usar administración nativa del sistema o del servicio cuando cubra el caso. Si no existe, se admite WebUI administrada como workload Incus. “Sin contraseña” no significa acceso anónimo abierto: solo se permite omitir un login propio cuando la interfaz quede local/aislada o herede una identidad confiable; acceso remoto/publicado requiere autenticación y autorización.
6. **Red completamente declarada:** cada puerto y flujo tiene estado deseado (`required-open`, `available-closed`, `must-remain-closed`), estado observado, protocolo, dirección, nodo/workload, propósito, responsable, alcance y evidencia. “Disponible pero cerrado” no abre el puerto. Lo desconocido se marca `unknown`, nunca se convierte por suposición en abierto, cerrado o seguro. El contrato de puertos es una parte de los contratos de topología (interfaces, segmentos, rutas, firewall y servicios), no un inventario de listeners por sí solo.
7. **Declarar antes de mutar:** evaluación y plan/diff preceden a activación; revisar efectos, secretos, datos persistentes, red y concurrencia; crear respaldo congruente y probar recuperación; obtener aprobación humana para cambios privilegiados o destructivos; registrar evidencia antes/después.
8. **Adaptadores explícitos:** Arch/EndeavourOS es el primer contexto de integración observado, no una promesa de paridad con NixOS. Separar configuración de usuario, servicios/init, políticas del kernel, filesystem, red y dispositivos. Linux genérico, NixOS, macOS y Windows vía WSL2/VM se incorporan solo con una ruta y pruebas propias.
9. **Trazabilidad y aprendizaje:** para cada componente explicar propósito, conceptos previos, configuración, dependencias, plan, verificación, síntomas de fallo, recuperación y límites. Las guías deben ser legibles para una persona y estructuradas para validación/herramientas, sin inventar una taxonomía universal ni agregar capas sin caso de uso.
10. **Privacidad del repositorio público:** registrar documentos/evidencia sanitizados; no guardar volcados crudos de hosts, secretos, direcciones, rutas personales ni datos sensibles.

## Línea base y cautelas

La evidencia sanitizada en `docs/evidence/2027-01-01/host-baseline.md` describe Btrfs/subvolúmenes, Snapper, Nix/Home Manager, Incus/KVM, repositorios Git-annex, artefactos DuckDB/Parquet y unidades systemd personalizadas. También señala que hay automatización existente fuera de Nix y una composición Docker heredada. Es contexto informado por el propietario, no mandato de reemplazarlo ni autorización para intervenir. Se debe inventariar y reconciliar antes de proponer cambios; no se debe forzar una topología ideal sobre datos/configuraciones previas.

La lectura de sockets aportada falló por falta de soporte `sock_diag`; el inventario de puertos permanece incompleto. `specs/network-policy.json` declara únicamente política deseada preliminar y lista vacía, no puertos actuales ni reglas ya aplicadas.

El estado deseado es todavía propuesta: no se conocen todas las arquitecturas, capacidades físicas, versiones, políticas de clasificación/retención, backend CAS, diseño de cluster, scheduler, identidad ni objetivos RPO/RTO. Los contratos aceptan esos datos únicamente cuando se midan o decidan; no deben rellenarse con valores inventados.

## Secuencia de ingeniería, sin reducir el objetivo

1. Registrar documentos fuente, decisiones, inventario/evidencia y límites de privacidad.
2. Aprobar contratos de nodo, storage, workload, red/puertos, secretos, observabilidad, operaciones y aceptación; identificar incógnitas bloqueantes.
3. Construir checks y composición Nix evaluable sin activar hosts; probar perfiles y combinaciones inválidas.
4. Preparar laboratorio Incus con VM/containers desechables, trazabilidad, aislamiento y cuotas; probar restore y fallos.
5. Integrar CAS, pipelines content-aware y almacenamiento columnar detrás de contratos, conservando objetos fuente y procedencia.
6. Validar interfaces nativas/WebUI, identidad y servicio de clientes/nodos; probar un cluster solo tras contratos de red, confianza, recursos y recuperación.
7. Aplicar cambios al equipo personal únicamente con plan, respaldo, consentimiento expreso y evidencia verificable del propietario.

## Criterio de soporte

Una combinación de SO/versión/arquitectura/capacidad tiene estado `supported`, `experimental`, `unsupported` o `not-applicable`, con evidencia y límites. No se declara soporte por mera evaluación Nix o porque la herramienta exista en nixpkgs.
