## ADDED Requirements

### Requirement: Alta de registro desde la web
El sistema SHALL permitir crear un registro de entreno desde `/registroentreno_create/` con
un formulario de cliente, ejercicio, peso levantado, repeticiones y fecha. Al guardarlo,
SHALL redirigir al detalle del registro creado.

#### Scenario: Alta correcta
- **WHEN** se envía el formulario con un cliente, un ejercicio de una rutina de ese cliente,
  peso 60.00, 10 repeticiones y la fecha de hoy
- **THEN** se crea el registro y se redirige a `/registroentreno_detail/<pk>/`

#### Scenario: Ejercicio de otro cliente
- **WHEN** se envía el formulario con un ejercicio que pertenece a la rutina de otro cliente
- **THEN** no se crea el registro y el formulario muestra "El ejercicio no pertenece a
  ninguna rutina de este cliente."

#### Scenario: Peso negativo
- **WHEN** se envía el formulario con peso -5
- **THEN** no se crea el registro y el campo peso muestra un error

#### Scenario: Cero repeticiones
- **WHEN** se envía el formulario con 0 repeticiones
- **THEN** no se crea el registro y el campo repeticiones muestra un error

#### Scenario: Fecha futura
- **WHEN** se envía el formulario con una fecha posterior a ahora
- **THEN** no se crea el registro y el formulario muestra "La fecha no puede ser futura."

#### Scenario: Registro duplicado
- **WHEN** se envía un registro con el mismo cliente, ejercicio y fecha que otro existente
- **THEN** el formulario muestra un error de duplicado y la respuesta es 200 (no 500)

### Requirement: Progreso por ejercicio
El sistema SHALL mostrar en `/progreso/<cliente_id>/<ejercicio_id>/` los registros de ese
cliente en ese ejercicio, ordenados por fecha ascendente, junto a la mejor marca (peso
máximo).

#### Scenario: Cliente con registros
- **WHEN** el cliente tiene registros de 50, 55 y 52.5 kg en "Press banca"
- **THEN** la página lista los tres por fecha y muestra como mejor marca 55.00 kg

#### Scenario: Sin registros
- **WHEN** el cliente no tiene registros en ese ejercicio
- **THEN** la página muestra "Todavía no hay registros para este ejercicio." con respuesta 200

#### Scenario: Cliente o ejercicio inexistente
- **WHEN** el `cliente_id` o el `ejercicio_id` no existen
- **THEN** el sistema responde 404

## MODIFIED Requirements

### Requirement: Listado de registros
El sistema SHALL mostrar en `/registroentreno_list/` los registros ordenados del más reciente
al más antiguo, con 5 registros por página, y SHALL permitir filtrar por los parámetros
opcionales `cliente` y `ejercicio` (ids). Los filtros SHALL mantenerse al cambiar de página.

#### Scenario: Paginación
- **WHEN** hay 12 registros y el usuario abre `/registroentreno_list/?page=3`
- **THEN** ve los 2 registros más antiguos y los controles de paginación

#### Scenario: Página fuera de rango
- **WHEN** el usuario abre una página que no existe, por ejemplo `?page=99`
- **THEN** el sistema responde 404

#### Scenario: Filtro por cliente
- **WHEN** el usuario abre `/registroentreno_list/?cliente=3`
- **THEN** solo ve registros del cliente con id 3

#### Scenario: Filtro con valor no numérico
- **WHEN** el usuario abre `/registroentreno_list/?cliente=abc`
- **THEN** se ignora el filtro y se muestra el listado completo, sin error 500
