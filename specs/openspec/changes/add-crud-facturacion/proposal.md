# Change: CRUD completo de facturación

## Why
La app `billing` solo permite ver clientes, facturas y cobros. Las vistas de crear y editar ya
están escritas en `billing/views.py`, pero no se pueden usar:
- no tienen URL (`cliente_update`, `cliente_delete`, etc. no existen y `reverse_lazy` fallaría);
- la plantilla `common/base_create_update.html` no existe;
- no hay vistas de borrado, aunque se importa `DeleteView`;
- al borrar un cliente con facturas o una factura con cobros, el `on_delete=PROTECT`
  provocaría un error 500.

Además, los modelos permiten importes y totales negativos y cobrar más de lo facturado.

## What Changes
- Rutas de crear, editar y borrar para `Cliente`, `Factura` y `Cobro`.
- Plantilla común `common/base_create_update.html` (usa `titulo_creacion`,
  `titulo_actualizacion` y `url_borrado`, como esperan las vistas actuales) y
  `common/base_confirm_delete.html`.
- Vistas `ClienteDeleteView`, `FacturaDeleteView` y `CobroDeleteView` que capturan
  `ProtectedError` y muestran un mensaje.
- Validaciones: total de factura ≥ 0, importe de cobro > 0 y suma de cobros ≤ total de la factura.
- Mensajes de confirmación con `django.contrib.messages` (ya existe `common/messages.html`).
- Botones "Nuevo", "Editar" y "Borrar" en los listados y detalles.

## Impact
- Affected specs: `facturacion`
- Affected code: `billing/models.py`, `billing/views.py`, `billing/urls.py`,
  `checkfit/urls.py` (las rutas de billing están duplicadas aquí; se dejan solo en
  `billing/urls.py` con `include`), `templates/common/`, `templates/billing/`, `billing/tests.py`
- **No breaking**: las URLs de listado y detalle actuales se mantienen igual.
