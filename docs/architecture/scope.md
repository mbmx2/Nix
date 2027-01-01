# Alcance arquitectónico inicial

**Estado:** propuesta para revisión; no equivale a soporte ya implementado.
**Ámbito:** repositorio `mbmx2/Nix`.

## Propósito

Este repositorio es la fuente de verdad versionada para los artefactos y decisiones propios de Nix: flakes e inputs fijados, paquetes y overlays, módulos, perfiles, composición por host, adaptadores Nix y validaciones. Debe permitir reutilizar esas declaraciones sin fingir que todos los sistemas operativos, arquitecturas o equipos son equivalentes.

Nix compone y construye cierres reproducibles. La configuración de un sistema, el ciclo de vida de una VM, la ejecución de trabajos y la protección de datos tienen responsables y adaptadores propios. El repositorio puede declarar la integración Nix con esas capas, pero no las reemplaza.

## Límites de responsabilidad

| Área | Fuente de verdad propuesta | Responsabilidad de este repositorio |
| --- | --- | --- |
| Paquetes, versiones e inputs | Flake y `flake.lock` | Declarar, fijar, evaluar y probar paquetes y cierres. |
| Entorno de usuario | Home Manager y perfiles | Componer herramientas y configuración exportable por perfil/host. |
| Sistema anfitrión | Adaptador específico del sistema | Mantener solo integración Nix demostrada; no asumir que Linux no-NixOS equivale a NixOS. |
| Store, cache y builders | Configuración Nix por host/servicio | Declarar clientes y políticas Nix; credenciales fuera de Git. No mover el store en forma genérica. |
| VMs y contenedores | Virtualizador/orquestador elegido | En el futuro, aportar imágenes o configuración Nix de invitados; no ser el controlador universal del ciclo de vida. |
| Datos persistentes/CAS/backups | Contratos y servicios del dominio de datos | Empaquetar o configurar consumidores Nix; no almacenar datos de usuario ni definir Nix store como backup. |
| Identidad y secretos | Sistema de identidad/secretos | Declarar referencias e integración; nunca guardar valores secretos en claro. |
| Automatización de cambios | Orquestador y adaptadores | Proveer herramientas/configuración Nix; no activar cambios privilegiados desde CI sin aprobación. |

## Primera etapa propuesta

1. Inventariar de forma no destructiva cada equipo objetivo: distro/versión, arquitectura, RAM, almacenamiento, método y versión de Nix, y necesidades de GUI. La afirmación inicial de plataformas se limita a **Arch Linux y EndeavourOS**; cada arquitectura solo pasa a `supported` después de evaluación y pruebas propias.
2. Crear una flake pequeña con lockfile, checks de evaluación y perfiles seleccionables. Mantener el perfil base liviano; las herramientas de desarrollo, operador, datos y laboratorio son opt-in.
3. Evaluar Home Manager standalone para el entorno de usuario en Arch/EndeavourOS. No administrar en esta etapa particiones, montajes, firewall, políticas MAC, gestor de paquetes anfitrión ni servicios privilegiados.
4. Probar evaluación y activación consentida en una máquina de laboratorio o VM desechable antes de declarar compatibilidad. CI evalúa y prueba, no activa hosts.
5. Añadir cache/builder remoto solo si mediciones muestran que compensa. Son distribución/compilación de closures compatibles, no un scheduler de tareas ni una forma de compartir CPU/RAM entre equipos.

## Capas Nix dentro del repositorio

- **Inputs y paquetes:** flake, lock, overlays o paquetes propios cuando hagan falta.
- **Capacidades:** módulos pequeños y componibles, separando opciones comunes de detalles específicos de plataforma.
- **Perfiles:** conjuntos explícitos de capacidades, con perfiles mínimos para equipos limitados y perfiles más amplios solo donde se necesiten.
- **Hosts:** composición de perfil y hechos no secretos del equipo; no duplicar módulos ni incluir datos sensibles.
- **Adaptadores:** Home Manager standalone para el primer entorno propuesto; otros adaptadores solo con matriz y evidencia de soporte.
- **Validación:** formato, evaluación de flake, checks y fixtures negativos; separar siempre evaluación de activación.

## Fuera del alcance de la primera etapa

- Prometer paridad entre sistemas operativos o arquitecturas sin pruebas.
- Administrar automáticamente todo el host Arch/EndeavourOS o mover `/nix` a un volumen dedicado.
- Construir un sistema CAS, indexador, plataforma de analítica o backup dentro del store Nix.
- Elegir todavía un virtualizador, un scheduler, una UI de administración o un backend de datos.
- Exponer herramientas o servicios remotos sin definir antes autenticación, autorización, límites y auditoría.

## Criterios para ampliar soporte

Una plataforma/arquitectura no se etiqueta como compatible solo porque Nix evalúe. Debe tener: versiones soportadas declaradas, evaluación de los perfiles objetivo, prueba de instalación/activación reversible en entorno de laboratorio, límites y fallos documentados, y evidencia revisable. `nix flake check` demuestra solo los checks que efectivamente ejecuta.

## Decisiones aún abiertas

- Arquitecturas exactas presentes en los equipos y orden de soporte.
- Versión/método de instalación de Nix y uso de daemon en cada host.
- Adopción y límites de Home Manager standalone.
- Si NixOS, macOS y WSL2 se incorporan después, y con qué criterios.
- Necesidad medida de binary cache y builders, y sus claves de confianza.
- Herramienta de virtualización, backend CAS, identidad/secretos, backup y orquestación.
- Perfiles concretos y presupuestos de recursos por equipo.
