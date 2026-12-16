# registro-entrenos Specification

## Purpose
Guardar y consultar el progreso real de cada cliente: qué peso ha levantado y cuántas
repeticiones ha hecho en cada ejercicio de su rutina y en qué fecha. Con ese histórico el
entrenador puede ajustar la rutina y el cliente ve su evolución.

Estado actual en el código: modelo `core.models.RegistroEntreno`, vistas
`RegistroEntrenoListView` y `RegistroEntrenoDetailView`, rutas `registroentreno_list/` y
`registroentreno_detail/<pk>/`. Los registros solo se pueden dar de alta desde el admin de
Django.

## Requirements

### Requirement: Modelo de registro de entreno
El sistema SHALL guardar cada registro con cliente (`Usuario`), ejercicio (`Ejercicio`),
peso levantado en kg (decimal con 2 decimales), repeticiones (entero positivo) y fecha
(por defecto, la fecha y hora actual).

#### Scenario: Registro con fecha por defecto
- **WHEN** se crea un `RegistroEntreno` sin indicar la fecha
- **THEN** la fecha guardada es la fecha y hora del momento de creación

#### Scenario: Registro duplicado
- **WHEN** se intenta guardar un segundo registro con el mismo cliente, ejercicio y fecha
- **THEN** la base de datos lo rechaza por la restricción `unique_together (cliente, ejercicio, fecha)`

### Requirement: Integridad del histórico
El sistema SHALL impedir que se borre un cliente o un ejercicio que tenga registros de
entreno (`on_delete=PROTECT`).

#### Scenario: Borrar un ejercicio con registros
- **WHEN** se intenta borrar un `Ejercicio` que tiene registros asociados
- **THEN** Django lanza `ProtectedError` y el ejercicio no se borra

### Requirement: Listado de registros
El sistema SHALL mostrar en `/registroentreno_list/` los registros ordenados del más reciente
al más antiguo, con 5 registros por página.

#### Scenario: Paginación
- **WHEN** hay 12 registros y el usuario abre `/registroentreno_list/?page=3`
- **THEN** ve los 2 registros más antiguos y los controles de paginación

#### Scenario: Página fuera de rango
- **WHEN** el usuario abre una página que no existe, por ejemplo `?page=99`
- **THEN** el sistema responde 404

### Requirement: Detalle de un registro
El sistema SHALL mostrar en `/registroentreno_detail/<pk>/` todos los campos de un registro.

#### Scenario: Registro inexistente
- **WHEN** el usuario abre el detalle de un `pk` que no existe
- **THEN** el sistema responde 404
