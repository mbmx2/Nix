# Línea base de integración del host (sanitizada)

- **Procedencia:** evidencia textual entregada por el propietario en un adjunto el 2027-01-01.
- **Clase:** `user-provided`; no inspeccionada directamente por el asistente.
- **Redacción:** host, usuario, rutas exactas, nombres de instancias/servicios, identidades, grupos, IDs, archivos de entorno y datos sensibles omitidos o generalizados.
- **Alcance:** esta ficha informa el diseño Nix requerido; no autoriza cambios ni declara el estado actual verificado.

## Hechos reportados

- Equipo personal Arch Linux, arquitectura x86_64 y kernel de rama LTS. La evidencia no incluye un inventario confiable de RAM/CPU completa ni de todos los equipos del usuario.
- Btrfs con subvolúmenes separados para raíz, home, Nix, persistencia, virtualización, laboratorio, entornos efímeros, entrada/proyecciones y varios dominios de datos. Algunas áreas usan `noexec`; ciertas áreas muestran atributo NOCOW. No se concluye que el diseño sea óptimo ni se recomienda cambiarlo sin revisar requisitos y recuperación.
- Snapper tiene perfiles para raíz, dominios de datos y proyectos; esto no demuestra restauración probada ni backup fuera del equipo.
- Nix 2.35.2 y `nix-daemon` fueron reportados; Home Manager está instalado para el entorno de usuario. La salida muestra configuración/unidades locales, no la fuente Git que las generó ni cobertura total.
- Incus está instalado con pools Btrfs y soporte KVM; existen definiciones de VMs y contenedores, en el momento del reporte detenidas. No se copian nombres ni configuración de red.
- Hay varios repositorios Git por dominio con git-annex. En los valores inspeccionados no aparecen backend ni remotos configurados; una configuración muestra formato git-annex v10. El contenido de los directorios observado era mínimo, por lo que no se infiere que el CAS esté operativo o respaldado.
- Un watcher/servicio de ingesta existente mueve elementos desde una zona de entrada a dominios, cambia propietario, ejecuta comandos Git-annex, hace commits y crea proyecciones. Es una unidad local con comandos imperativos; no hay evidencia aquí de transacción, idempotencia completa, rollback o gestión desde el repo Nix.
- También existen unidades de vigilancia, snapshots y timers de usuario; parte de la configuración está enlazada desde el store Nix y parte vive fuera de él. Una unidad de auditoría captura errores con `|| true`, lo que debe revisarse para evitar resultados con apariencia de éxito.
- Hay rastros de DuckDB, Parquet, Backrest/Restic y procesamiento documental. Esto acredita experimentación local reportada, no un contrato de datos estable ni una política completa de retención/restore.
- Se reportó una instalación heredada de Paperless desplegada con Docker Compose y un archivo `.env`; no se recibieron valores del archivo. El requisito actual es no usar Docker para nuevos workloads y gestionar servicios/labs por Incus; cualquier migración de lo existente requiere decisión y plan separado.

## Desconocidos importantes

- RAM total, CPU/threads, espacio libre y límites de concurrencia por host; arquitectura y SO de los demás nodos.
- Estado real de red/puertos: el comando de inventario de sockets falló porque el kernel no ofreció la interfaz `sock_diag`; no se puede inferir qué puertos están expuestos.
- Versiones/repositorios de configuración completos, perfiles de seguridad efectivos, modo de enforcement, ACLs completos, secrets backend, claves/remotos Git-annex, integridad de objetos y evidencia de restore.
- Configuración exacta de Incus, autenticación de UIs, políticas de firewall/red, imágenes, cuotas y estado de los servicios.

## Uso permitido de esta evidencia

Usar estos datos para identificar adaptadores y contratos que el repo Nix debe poder expresar; no emitir comandos de mutación ni replicar rutas/configuración literal. Antes de diseñar una migración, solicitar inventario adicional de solo lectura y validar cada hecho con el propietario. Los valores desconocidos permanecen desconocidos hasta contar con evidencia.
