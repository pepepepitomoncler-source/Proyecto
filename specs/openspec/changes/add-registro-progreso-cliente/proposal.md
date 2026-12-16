# Change: Registro de progreso del cliente desde la web

## Why
Hoy los registros de entreno solo se pueden crear desde el admin de Django, así que el
cliente no puede apuntar lo que ha levantado y el entrenador no tiene datos para ajustar la
rutina. Además, el modelo acepta datos incoherentes: un registro de un ejercicio que no
pertenece a ninguna rutina del cliente, pesos negativos o fechas futuras.

Uno de los objetivos del README es: *"Permitir al cliente consultar su rutina y registrar su
progreso"*.

## What Changes
- Nuevo formulario web para crear un registro de entreno (`/registroentreno_create/`).
- Validaciones: el ejercicio debe ser de una rutina del cliente, peso ≥ 0, repeticiones ≥ 1
  y fecha no futura.
- Mensaje de error claro (en lugar de un error 500) cuando el registro está duplicado.
- Filtro del listado por cliente y por ejercicio (`?cliente=<id>&ejercicio=<id>`).
- Vista de progreso por ejercicio: mejor marca y evolución del peso.
- Limpieza: borrar las plantillas duplicadas con errata `core/resgistroentreno_*.html`.

## Impact
- Affected specs: `registro-entrenos`
- Affected code: `core/models.py`, `core/views.py`, `core/urls.py`, `core/forms.py` (nuevo),
  `core/tests.py`, `templates/core/registroentreno_*.html`
- Dependencia: mientras no exista el login (`speckit/001-login-registro-roles`), el cliente
  se elige en el formulario. Cuando exista, se tomará del usuario con la sesión iniciada.
