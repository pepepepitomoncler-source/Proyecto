## ADDED Requirements

### Requirement: Crear y editar registros de facturación
El sistema SHALL permitir crear y editar clientes, facturas y cobros desde
`/<modelo>_create/` y `/<modelo>_update/<pk>/`, con un formulario común. Al guardar, SHALL
redirigir a la página de edición del objeto y mostrar un mensaje de confirmación.

#### Scenario: Crear un cliente
- **WHEN** se envía `/cliente_create/` con nombre "Ana", apellidos "López Gil", NIF
  "12345678Z" y email "ana@example.com"
- **THEN** se crea el cliente, se redirige a `/cliente_update/<pk>/` y se muestra
  "Cliente guardado correctamente."

#### Scenario: Email duplicado
- **WHEN** se crea un cliente con un email que ya usa otro cliente
- **THEN** no se crea y el campo email muestra un error de unicidad

#### Scenario: Editar un objeto inexistente
- **WHEN** se abre `/factura_update/9999/` y esa factura no existe
- **THEN** el sistema responde 404

### Requirement: Borrar registros de facturación
El sistema SHALL permitir borrar clientes, facturas y cobros desde `/<modelo>_delete/<pk>/`
tras una página de confirmación. Si el objeto tiene dependencias protegidas, SHALL
mantenerlo y mostrar un mensaje de error.

#### Scenario: Borrar un cobro
- **WHEN** se confirma el borrado de un cobro
- **THEN** el cobro se elimina y se redirige a `/cobro_list/`

#### Scenario: Borrar un cliente con facturas
- **WHEN** se confirma el borrado de un cliente que tiene facturas
- **THEN** el cliente no se borra, se redirige a su detalle y se muestra "No se puede borrar:
  tiene facturas asociadas."

#### Scenario: Borrar una factura con cobros
- **WHEN** se confirma el borrado de una factura que tiene cobros
- **THEN** la factura no se borra y se muestra "No se puede borrar: tiene cobros asociados."

### Requirement: Importes válidos
El sistema SHALL rechazar facturas con total negativo y cobros con importe menor o igual
que 0. La suma de los cobros de una factura SHALL NOT superar su total.

#### Scenario: Cobro con importe 0
- **WHEN** se registra un cobro de 0.00 €
- **THEN** no se guarda y el campo importe muestra un error

#### Scenario: Cobro por encima del pendiente
- **WHEN** una factura de 100.00 € tiene ya un cobro de 80.00 € y se registra otro de 30.00 €
- **THEN** no se guarda y se muestra "El importe supera lo pendiente de la factura (20.00 €)."

#### Scenario: Pago exacto del pendiente
- **WHEN** una factura de 100.00 € tiene un cobro de 80.00 € y se registra otro de 20.00 €
- **THEN** se guarda el cobro

#### Scenario: Editar un cobro existente
- **WHEN** se edita un cobro de 80.00 € de una factura de 100.00 € y se guarda sin cambiar el importe
- **THEN** se guarda sin error (el cobro no se suma dos veces)

## MODIFIED Requirements

### Requirement: Listados paginados
El sistema SHALL mostrar los listados de clientes, facturas y cobros con 3 elementos por
página: clientes por apellidos y nombre, facturas por número y cobros del más reciente al
más antiguo. Cada listado SHALL tener un botón "Nuevo" que lleve a `/<modelo>_create/`.

#### Scenario: Listado de cobros
- **WHEN** el usuario abre `/cobro_list/`
- **THEN** ve como mucho 3 cobros, empezando por el de fecha más reciente, y un botón
  "Nuevo cobro"
