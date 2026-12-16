# Feature Specification: Notificaciones de la rutina del día

**Feature Branch**: `002-notificaciones-rutina`
**Created**: 2026-12-16
**Status**: Draft
**Input**: "Al entrar en la web, el cliente tiene que ver un aviso con lo que le toca hoy, por
ejemplo 'hoy toca pecho'."

## Contexto

El README describe una tabla `notificaciones` que se consulta al entrar para mostrar avisos
como *"hoy toca pecho"*, generados por una tarea diaria que revisa qué rutina toca a cada
cliente. Nada de eso existe todavía en el código: `core.Rutina` no indica qué días de la
semana se hace, y no hay ningún modelo de notificación.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Ver el aviso de la rutina de hoy (Priority: P1)

Un cliente entra en su panel y ve un aviso con el nombre de la rutina que le toca hoy.

**Why this priority**: Es el valor principal de la funcionalidad: el cliente sabe qué entrenar
sin preguntar al entrenador.

**Independent Test**: Crear una rutina asignada a un cliente para el lunes, generar las
notificaciones de un lunes y comprobar que el panel del cliente muestra "Hoy toca: <rutina>".

**Acceptance Scenarios**:

1. **Given** un cliente con la rutina "Pecho y tríceps" asignada los lunes, **When** se
   generan las notificaciones un lunes y el cliente abre `/panel/`, **Then** ve el aviso
   "Hoy toca: Pecho y tríceps".
2. **Given** el mismo cliente, **When** abre `/panel/` un martes, **Then** no ve ningún aviso
   de rutina.
3. **Given** un cliente con dos rutinas el mismo día, **When** abre el panel, **Then** ve un
   aviso por cada rutina.

---

### User Story 2 - Marcar avisos como leídos (Priority: P2)

El cliente ve cuántos avisos tiene sin leer en la cabecera y puede marcarlos como leídos.

**Why this priority**: Mejora la experiencia, pero el aviso ya es útil sin ella.

**Independent Test**: Con dos notificaciones sin leer, comprobar que la cabecera muestra "2",
marcar una como leída y comprobar que pasa a "1".

**Acceptance Scenarios**:

1. **Given** un cliente con 2 notificaciones sin leer, **When** carga cualquier página,
   **Then** la cabecera muestra un contador con "2".
2. **Given** ese cliente, **When** pulsa "Marcar como leída" en una notificación, **Then** el
   contador pasa a "1" y la notificación aparece como leída en `/notificaciones/`.
3. **Given** un cliente, **When** intenta marcar como leída una notificación de otro cliente
   (cambiando el id en la petición), **Then** recibe 404.

---

### User Story 3 - El entrenador indica los días de cada rutina (Priority: P1)

Al crear o editar una rutina, el entrenador elige qué días de la semana la hace el cliente.

**Why this priority**: Sin días asignados no se puede generar ningún aviso.

**Independent Test**: Guardar una rutina con lunes y jueves desde el admin y comprobar que
se guardan esos dos días.

**Acceptance Scenarios**:

1. **Given** una rutina, **When** el entrenador marca lunes y jueves, **Then** la rutina queda
   asignada a esos dos días.
2. **Given** una rutina sin ningún día marcado, **When** se generan las notificaciones,
   **Then** no se crea ningún aviso para ella.

### Edge Cases

- La tarea diaria se ejecuta dos veces el mismo día: no se crean avisos duplicados.
- La tarea no se ejecuta un día (servidor caído): al día siguiente no se generan avisos
  atrasados, solo los de ese día.
- Cambio de día según la zona horaria: "hoy" se calcula en `Europe/Madrid`, no en UTC.
- La rutina se borra después de generar el aviso: el aviso se borra con ella.
- Un usuario con rol entrenador o admin no recibe avisos de rutina.
- Avisos antiguos: los leídos con más de 30 días se borran en la misma tarea diaria.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: El sistema DEBE permitir asignar a cada rutina cero o más días de la semana
  (lunes a domingo).
- **FR-002**: El sistema DEBE generar una vez al día, para cada cliente, un aviso por cada
  rutina suya asignada al día de la semana actual.
- **FR-003**: La generación DEBE poder ejecutarse varias veces el mismo día sin crear
  duplicados (idempotente).
- **FR-004**: El sistema DEBE mostrar en `/panel/` los avisos del día del cliente con sesión
  iniciada.
- **FR-005**: El sistema DEBE mostrar en la cabecera el número de avisos sin leer del usuario.
- **FR-006**: El sistema DEBE permitir al cliente marcar como leído un aviso suyo, y SOLO suyo.
- **FR-007**: El sistema DEBE listar en `/notificaciones/` todos los avisos del usuario, del
  más reciente al más antiguo, con 10 por página.
- **FR-008**: El sistema DEBE borrar los avisos leídos con más de 30 días.

### Key Entities

- **Rutina** (existe): se le añaden los días de la semana en que se hace.
- **Notificacion** (nueva): destinatario (`Usuario`), rutina relacionada, mensaje, fecha
  del aviso, leída sí/no y fecha de creación.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: el 100 % de los clientes con una rutina asignada al día actual tienen su aviso
  después de ejecutar la tarea.
- **SC-002**: ejecutar la tarea 2 veces el mismo día deja el mismo número de notificaciones
  que ejecutarla 1 vez.
- **SC-003**: la generación diaria tarda menos de 5 segundos con 1.000 clientes.
- **SC-004**: ningún cliente puede ver ni modificar avisos de otro cliente (test con dos clientes).

## Assumptions

- Depende de `001-login-registro-roles`: hace falta saber qué usuario tiene la sesión iniciada.
- Los avisos solo se muestran dentro de la web; no se envían por email ni push.
