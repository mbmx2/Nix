# ADR 0001: alcance de plataforma inicial

- **Estado:** propuesta, pendiente de aprobación del propietario.
- **Fecha:** 2027-01-01.
- **Contexto:** el repositorio está vacío y la visión busca administrar de forma reproducible la capa Nix entre equipos heterogéneos, incluidos algunos de bajos recursos. El primer entorno que el propietario identificó es Arch Linux y EndeavourOS.

## Decisión propuesta

1. Mantener este repositorio como fuente de verdad de configuración y distribución relacionadas con Nix, incluyendo declaraciones de integración; no convertirlo en la autoridad de datos CAS, identidad, orquestación ni ciclo de vida de VMs.
2. Usar Arch Linux y EndeavourOS como primeros objetivos de validación. No afirmar soporte de una arquitectura hasta inventariarla y probarla; el soporte de otra distro o sistema queda fuera de esta etapa.
3. Empezar por entorno de usuario y perfiles componibles; evaluar Home Manager standalone como adaptador. La administración privilegiada del host no se activa en la primera etapa.
4. Hacer que el perfil mínimo sea liviano y que las capacidades costosas sean opt-in. Medir antes de delegar builds a una cache o builder remoto.
5. Mantener fuera del repositorio secretos en claro, archivos de usuarios, datos operativos y procedimientos genéricos para mover el Nix store.
6. Posponer virtualización, CAS, analítica y workflows hasta que haya contratos y pruebas propios. Nix podrá empaquetar y configurar sus componentes, pero no sustituir sus controladores.

## Consecuencias

- La portabilidad será explícita y basada en evidencia, no una promesa de comportamiento uniforme.
- El primer resultado puede ser útil sin instalar el catálogo completo ni exigir recursos de servidor en cada equipo.
- Las configuraciones de host que dependan de permisos, kernel, init o filesystem requerirán adaptadores y validación específicos.
- La capacidad de construir en remoto podrá reducir carga local, pero no resolverá por sí misma la ejecución distribuida.

## Alternativas consideradas

- **Soportar todos los sistemas desde el comienzo:** se descarta para la primera etapa porque no se han inventariado ni probado equipos y adaptadores.
- **Administrar el host completo mediante Nix desde el primer cambio:** se pospone por el riesgo y las diferencias de plataforma; requiere respaldo, activación revisada y recuperación demostrada.
- **Instalar un perfil idéntico en cada equipo:** se descarta porque los recursos y roles varían.
- **Usar Nix como plano de control de VMs, datos y jobs:** se descarta; Nix produce configuraciones/cierres reproducibles, no reemplaza virtualizadores, almacenes ni schedulers.

## Aprobación pendiente

Confirmar si Home Manager standalone es el adaptador inicial deseado, inventariar arquitecturas/versiones de Arch y EndeavourOS, y acordar qué cambios de host se permitirían después de la fase de laboratorio.
