# ADR 0001: límites e integración de plataforma

- **Estado:** requisitos del propietario aceptados; mecanismos específicos y estado deseado todavía propuestos.
- **Fecha:** 2027-01-01.
- **Contexto:** la visión entregada busca una capa Nix desacoplada, reproducible y extensible a equipos, laboratorios, almacenamiento, automatización y UIs. El propietario identifica Arch Linux/EndeavourOS como contexto personal de referencia y pide no intervenir ese sistema desde esta sesión.

## Decisiones de alcance

1. Este repositorio será fuente de verdad de configuración Nix y de contratos declarativos versionados para las integraciones del proyecto. No se convierte en el almacén autoritativo de datos ni en un scheduler universal.
2. La arquitectura objetivo es integral y no se limita a instalar paquetes. El desarrollo se secuencia por riesgo y evidencia, sin llamar “MVP” al alcance final.
3. Arch Linux y EndeavourOS son objetivos iniciales de integración; cada combinación y arquitectura requiere inventario y pruebas. El dato x86_64 observado no generaliza a todos los equipos.
4. Incus es el requisito para gestionar nuevos workloads de virtualización/laboratorio; Docker no es el runtime objetivo para ellos. No se migran servicios existentes sin inventario, plan, backup y aprobación.
5. Las UIs nativas son preferidas. Una WebUI es fallback cuando no haya interfaz nativa suficiente y se administra como workload Incus. No se permite acceso remoto anónimo; una interfaz sin login propio debe estar restringida/aislada o protegida por identidad confiable.
6. La documentación conserva registros visibles, documentos entregados/generados, evidencia y contratos, con sanitización obligatoria para el repositorio público. No se archivan mensajes internos del agente ni volcados sensibles sin redactar.
7. Ninguna declaración en Git autoriza por sí misma mutación del host. Los cambios privilegiados/destructivos requieren plan, revisión, recuperación y consentimiento explícito.

## Consecuencias

- La configuración será portable por contratos y adaptadores, no idéntica en cada sistema.
- La capacidad, roles y perfiles de cada nodo serán datos explícitos; el perfil mínimo no debe forzar herramientas pesadas.
- CAS, extracción content-aware y datos columnares tienen contratos y ciclo de vida separados del Nix store.
- El reporte recibido muestra áreas ya configuradas y servicios imperativos; se tratan como estado preexistente que debe reconciliarse, no como permiso para reinstalar o reemplazar.
- Aún no están aprobados Home Manager como único adaptador de usuario, backend CAS, motor final columnar, sistema de identidad, scheduler, cache/builder ni política de almacenamiento físico.

## Alternativas rechazadas

- **Una configuración idéntica para todos los hosts:** ignora OS, arquitectura, recursos y dispositivos.
- **Nix como controlador directo de toda infraestructura/datos:** confunde composición de cierres con ciclo de vida de VMs, datos y ejecución.
- **Docker como base de los nuevos labs:** no cumple el requisito del propietario de administrar esos workloads mediante Incus.
- **Despliegue automático al recibir un commit:** no ofrece revisión del plan, aprobación ni evidencia/recuperación suficientes.
