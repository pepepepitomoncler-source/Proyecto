# Feature Specification: Login, registro y permisos por rol

**Feature Branch**: `001-login-registro-roles`
**Created**: 2026-12-16
**Status**: Draft
**Input**: "Los usuarios tienen que poder registrarse e iniciar sesión, y cada uno debe ver
solo lo que le corresponde según su rol: administrador, entrenador o cliente."

## Contexto

Hoy Check&Fit no tiene autenticación en la web: cualquiera puede abrir `/usuario_list/`,
`/rutina_list/` o `/registroentreno_list/` y ver los datos de todos los clientes. Además, el
modelo `core.Usuario` guarda la contraseña en un `CharField` (`contrasena`) sin cifrar, y el
rol es un texto libre (`rol = CharField(max_length=50)`).

El README fija como objetivo *"un sistema de autenticación y autorización por roles
(administrador, entrenador, cliente)"*.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Iniciar y cerrar sesión (Priority: P1)

Un usuario registrado entra con su email y contraseña y llega a su panel. Cuando termina,
cierra la sesión.

**Why this priority**: Sin sesión no se puede saber quién es el usuario, y el resto de
historias (y la spec 002) dependen de eso.

**Independent Test**: Crear un usuario en un test, hacer POST a `/login/` y comprobar que la
respuesta redirige a `/panel/` y que la sesión tiene el usuario.

**Acceptance Scenarios**:

1. **Given** un usuario con email `ana@example.com` y contraseña `Fuerte.2026`, **When**
   envía el formulario de login con esos datos, **Then** se le redirige a `/panel/` y la
   cabecera muestra su nombre.
2. **Given** el mismo usuario, **When** envía una contraseña incorrecta, **Then** sigue en
   `/login/` y ve "Email o contraseña incorrectos." (sin decir cuál de los dos falla).
3. **Given** un usuario con sesión iniciada, **When** pulsa "Cerrar sesión", **Then** se
   cierra la sesión y vuelve a la portada.

---

### User Story 2 - Registro de clientes (Priority: P2)

Una persona nueva se registra como cliente con su nombre, email y contraseña.

**Why this priority**: Permite que los clientes de un entrenador se den de alta solos, pero
el entrenador o el admin pueden crearlos mientras tanto desde el admin.

**Independent Test**: POST a `/registro/` con datos válidos y comprobar que se crea el
usuario con rol `cliente`, la contraseña cifrada y la sesión iniciada.

**Acceptance Scenarios**:

1. **Given** el formulario de registro, **When** se envían nombre, email nuevo y dos
   contraseñas iguales que cumplen la política, **Then** se crea el usuario con rol
   `cliente`, se inicia la sesión y se redirige a `/panel/`.
2. **Given** un email ya registrado, **When** se intenta registrar otra vez (aunque sea con
   mayúsculas distintas, `Ana@Example.com`), **Then** se muestra "Ya existe una cuenta con
   este email."
3. **Given** el formulario de registro, **When** se envía una contraseña de menos de 8
   caracteres o totalmente numérica, **Then** se muestra el error de validación de Django.

---

### User Story 3 - Acceso según el rol (Priority: P1)

Cada rol solo accede a sus páginas: el cliente a sus rutinas y registros, el entrenador a
sus clientes y rutinas, y el administrador a todo, incluida la facturación.

**Why this priority**: Es el problema de seguridad principal (principio I de la constitución).

**Independent Test**: Con tres usuarios de prueba (uno por rol), pedir cada URL protegida y
comprobar el código de respuesta.

**Acceptance Scenarios**:

1. **Given** un visitante sin sesión, **When** abre `/rutina_list/`, **Then** se le
   redirige a `/login/?next=/rutina_list/`.
2. **Given** un cliente, **When** abre `/rutina_list/`, **Then** solo ve sus rutinas.
3. **Given** un cliente, **When** abre `/rutina_detail/<pk>/` de una rutina de otro cliente,
   **Then** recibe 404 (no se revela que existe).
4. **Given** un entrenador, **When** abre `/rutina_list/`, **Then** ve las rutinas que ha
   creado él.
5. **Given** un cliente o un entrenador, **When** abre `/factura_list/`, **Then** recibe 403.
6. **Given** un administrador, **When** abre cualquier listado, **Then** ve todos los datos.

### Edge Cases

- Login con un usuario desactivado (`is_active = False`): mismo mensaje genérico que con la
  contraseña mal.
- El campo `rol` no aparece en el formulario de registro, así que nadie puede registrarse como
  entrenador o administrador manipulando el POST.
- El parámetro `next` apunta a otra web (`?next=https://malicioso.com`): se ignora y se
  redirige a `/panel/`.
- Usuarios que ya existen con la contraseña en claro: se migran cifrando su contraseña.
- Email con espacios o mayúsculas: se normaliza (sin espacios y en minúsculas) antes de
  guardar y de comparar.
- Muchos intentos fallidos seguidos: [NEEDS CLARIFICATION: ¿bloquear la cuenta o limitar
  intentos por IP? Fuera del alcance de esta versión.]

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: El sistema DEBE permitir iniciar sesión con email y contraseña en `/login/` y
  cerrarla en `/logout/` (por POST).
- **FR-002**: El sistema DEBE guardar las contraseñas cifradas con el hasher de Django;
  el campo `Usuario.contrasena` en claro desaparece.
- **FR-003**: El sistema DEBE permitir el registro público en `/registro/` solo con rol
  `cliente`.
- **FR-004**: El sistema DEBE limitar `rol` a tres valores: `admin`, `entrenador` y
  `cliente`.
- **FR-005**: El sistema DEBE exigir sesión iniciada en todas las vistas de `core` y
  `billing` y en `/panel/`. La portada (`/`) sigue siendo pública.
- **FR-006**: El sistema DEBE filtrar los listados y detalles de `core` según el rol
  (historia 3).
- **FR-007**: El sistema DEBE restringir `billing` al rol `admin` (403 para los demás).
- **FR-008**: El sistema DEBE tratar el email sin distinguir mayúsculas ni minúsculas, tanto en
  el registro como en el login.

### Key Entities

- **Usuario**: persona que usa la aplicación. Nombre, email (único), rol, fecha de registro.
  Pasa a estar enlazado con el usuario de autenticación de Django, que guarda la contraseña
  cifrada y el estado activo/inactivo.
- **Entrenador**: perfil profesional enlazado a un `Usuario` con rol `entrenador`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: el 100 % de las URLs de `core` y `billing` devuelven 302 a `/login/` sin sesión
  (comprobado con un test que recorre todas).
- **SC-002**: ninguna fila de la base de datos contiene una contraseña en claro tras la
  migración.
- **SC-003**: un cliente no puede leer ningún dato de otro cliente en ninguna URL (test con
  dos clientes y todas las URLs de detalle → 404).
- **SC-004**: un usuario nuevo puede registrarse y llegar a su panel en menos de 1 minuto.
