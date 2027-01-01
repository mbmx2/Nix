# Contratos declarativos

`specs/` contiene intención de estado versionada y validable, separada de documentos históricos y hechos observados. No es una orden de aplicar cambios. El propietario aprueba el contrato; cada adaptador lo traduce a Nix, Incus o servicios de datos con plan, autorización y evidencia.

## Versión inicial

- `desired-state.json`: objetivos y políticas transversales, estado `proposed`.
- `schemas/platform.schema.json`: contrato raíz; referencia schemas locales de nodos, dominios de almacenamiento y workloads Incus.
- `schemas/node.schema.json`: plataforma, arquitectura, roles, recursos y capacidades por nodo.
- `schemas/storage-domain.schema.json`: clasificación, CAS, derivados columnares, acceso y recuperación.
- `schemas/incus-workload.schema.json`: tipo de instancia, imagen, límites, redes, persistencia, UI y ciclo de vida.

Los schemas usan JSON Schema Draft 2020-12 para que puedan validarse sin una implementación Nix particular. JSON es el formato inicial de intercambio; un YAML legible puede añadirse con conversión reproducible y validación idéntica.

## Reglas del contrato

- No inventar capacidades físicas: los datos de nodos requieren inventario y procedencia.
- No colocar secretos, rutas personales ni nombres de proyectos sensibles en ejemplos.
- Estado permitido: `proposed`, `approved`, `implemented`, `verified`; cada avance requiere evidencia del nivel correspondiente.
- Los perfiles expresan capacidades; límites reales se fijan en nodos/workloads y se contrastan con recursos observados.
- Datos CAS/columnar no se mezclan con Nix store. Todo derivado conserva hashes/procedencia y política de restauración.
- Incus es el proveedor de workloads declarado; no se define runtime Docker. Una WebUI no se considera segura solo por ejecutarse en una VM o contenedor.
- Validación de schema no prueba evaluación Nix, disponibilidad de paquete, activación, aislamiento o restore; esas garantías necesitan checks separados.

## Pendiente antes de considerar un estado final

Aprobar schemas/semántica, inventariar nodos, clasificar dominios, elegir backend CAS y política de cifrado/retención, fijar límites y autenticación, establecer RPO/RTO y definir pruebas de plan, drift, restauración y ciclo de vida. No activar nada usando el estado `proposed`.
