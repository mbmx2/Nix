# Contratos declarativos

`specs/` contiene intención de estado versionada y validable, separada de documentos históricos y hechos observados. No es una orden de aplicar cambios. El propietario aprueba el contrato; cada adaptador lo traduce a Nix, Incus o servicios de datos con plan, autorización y evidencia.

## Versión inicial

- `desired-state.json`: objetivos y políticas transversales, estado `proposed`.
- `network-policy.json`: única fuente de verdad para estados deseados/observados de puertos y política de entrada/salida; inventario actual incompleto. El contrato de plataforma lo referencia.
- `schemas/platform.schema.json`: contrato raíz; referencia schemas locales de nodos, dominios de almacenamiento y workloads Incus.
- `schemas/node.schema.json`: plataforma, arquitectura, roles, recursos y capacidades por nodo.
- `schemas/storage-domain.schema.json`: clasificación, CAS, derivados columnares, acceso y recuperación.
- `schemas/incus-workload.schema.json`: tipo de instancia, imagen, límites, redes, persistencia, UI y ciclo de vida.
- `schemas/network-policy.schema.json`: puertos/flows con estado deseado y observado, dueño, justificación y evidencia.

Los schemas declaran JSON Schema Draft 2020-12; debe ejecutarse un validador de ese dialecto y comprobar `$ref` antes de afirmar que los contratos pasan. JSON es el formato inicial de intercambio. Un YAML legible puede añadirse con conversión reproducible y validación idéntica.

Para validar localmente, instalar las herramientas declaradas en `tools/requirements-dev.txt`
y `tools/package.json`, luego ejecutar `python3 tools/validate-contracts.py`.

## Reglas del contrato

- No inventar capacidades físicas: los datos de nodos requieren inventario y procedencia.
- No colocar secretos, rutas personales ni nombres de proyectos sensibles en ejemplos.
- Estado permitido: `proposed`, `approved`, `implemented`, `verified`; cada avance requiere evidencia del nivel correspondiente.
- Perfiles expresan capacidades; límites reales se fijan en nodos/workloads y se contrastan con recursos observados.
- Datos CAS/columnar no se mezclan con Nix store. Todo derivado conserva hashes/procedencia y política de restauración.
- Incus es el proveedor de workloads declarado; no se define runtime Docker. Una WebUI no se considera segura solo por ejecutarse en una VM o contenedor.
- Cada listener/flujo de red debe tener entrada explícita; `available-closed` y `must-remain-closed` no autorizan apertura. Unknown no equivale a cerrado.
- Validación de schema no prueba evaluación Nix, disponibilidad de paquete, activación, aislamiento o restore; esas garantías necesitan checks separados.

## Pendiente antes de considerar un estado final

Aprobar schemas/semántica, inventariar nodos, clasificar dominios, elegir backend CAS y política de cifrado/retención, fijar límites y autenticación, establecer RPO/RTO y definir pruebas de plan, drift, restauración, puertos y ciclo de vida. No activar nada usando el estado `proposed`.
