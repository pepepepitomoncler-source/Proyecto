# facturacion Specification

## Purpose
Llevar la facturación del entrenador o del club: los clientes a los que se factura, las
facturas emitidas y los cobros recibidos de cada factura.

Estado actual en el código: app `billing` con los modelos `Cliente`, `Factura` y `Cobro`,
y vistas de listado y detalle (`/cliente_list/`, `/factura_list/`, `/cobro_list/` y sus
`_detail/<pk>/`). En `billing/views.py` ya existen `ClienteCreateView`, `ClienteUpdateView`,
`FacturaCreateView`, `FacturaUpdateView`, `CobroCreateView` y `CobroUpdateView`, pero no
están enlazadas en ninguna URL, falta la plantilla `common/base_create_update.html` y no
existen las vistas de borrado.

## Requirements

### Requirement: Datos del cliente de facturación
El sistema SHALL guardar de cada cliente nombre, apellidos, NIF y email, con NIF y email
únicos.

#### Scenario: NIF repetido
- **WHEN** se guarda un cliente con un NIF que ya tiene otro cliente
- **THEN** la base de datos lo rechaza por la restricción de unicidad

### Requirement: Factura asociada a un cliente
El sistema SHALL guardar de cada factura cliente, número de factura único, concepto, fecha
(por defecto, hoy) y total (decimal, por defecto 0).

#### Scenario: Número de factura repetido
- **WHEN** se guarda una factura con un número que ya existe
- **THEN** la base de datos lo rechaza

### Requirement: Cobro asociado a una factura
El sistema SHALL guardar de cada cobro la factura, la fecha (por defecto, hoy) y el importe.

#### Scenario: Borrar una factura con cobros
- **WHEN** se intenta borrar una factura que tiene cobros
- **THEN** Django lanza `ProtectedError` y la factura no se borra

### Requirement: Listados paginados
El sistema SHALL mostrar los listados de clientes, facturas y cobros con 3 elementos por
página: clientes por apellidos y nombre, facturas por número y cobros del más reciente al
más antiguo.

#### Scenario: Listado de cobros
- **WHEN** el usuario abre `/cobro_list/`
- **THEN** ve como mucho 3 cobros, empezando por el de fecha más reciente
