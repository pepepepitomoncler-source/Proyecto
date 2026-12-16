# Tasks: Login, registro y permisos por rol

**Input**: [spec.md](./spec.md) y [plan.md](./plan.md)
**Formato**: `[ID] [P?] [Historia] Descripción` — `[P]` = se puede hacer en paralelo (archivos distintos)

## Phase 1: Setup

- [ ] T001 Añadir `LOGIN_URL`, `LOGIN_REDIRECT_URL` y `LOGOUT_REDIRECT_URL` en `checkfit/settings.py`
- [ ] T002 [P] Crear `core/mixins.py` vacío y `core/forms.py` vacío

## Phase 2: Foundational (bloquea las historias)

- [ ] T003 Añadir `Usuario.user = OneToOneField(..., null=True)` y `Usuario.Rol` en `core/models.py`
- [ ] T004 Migración de datos: crear `auth.User` por cada `Usuario` con `make_password(contrasena)` y normalizar los roles
- [ ] T005 Migración final: `user` obligatorio, `rol` con `choices` y borrar `contrasena`
- [ ] T006 Test: tras migrar, ningún `User.password` coincide con la contraseña antigua en claro (SC-002)

## Phase 3: User Story 1 - Iniciar y cerrar sesión (P1) 🎯 MVP

- [ ] T007 [US1] `EmailAuthenticationForm` en `core/forms.py` (etiqueta "Email", pasa a minúsculas)
- [ ] T008 [US1] Rutas `login/` (`LoginView`) y `logout/` (`LogoutView`) en `core/urls.py`
- [ ] T009 [P] [US1] Plantilla `templates/core/login.html`
- [ ] T010 [P] [US1] Nombre del usuario y botón "Cerrar sesión" (form POST) en `templates/common/header.html`
- [ ] T011 [US1] Tests: login correcto, contraseña mal, usuario inactivo, `next` externo, logout

## Phase 4: User Story 3 - Acceso según el rol (P1)

- [ ] T012 [US3] `RolQuerysetMixin` y `SoloAdminMixin` en `core/mixins.py`
- [ ] T013 [US3] Aplicar `LoginRequiredMixin` + `RolQuerysetMixin` a las 10 vistas de `core/views.py`
- [ ] T014 [P] [US3] Aplicar `LoginRequiredMixin` + `SoloAdminMixin` a las vistas de `billing/views.py`
- [ ] T015 [P] [US3] `LoginRequiredMixin` en `PanelView` (`common/views.py`)
- [ ] T016 [US3] Test que recorre todas las URLs de `core` y `billing` sin sesión → 302 a `/login/` (SC-001)
- [ ] T017 [US3] Tests con dos clientes, un entrenador y un admin: listados filtrados, detalle ajeno → 404, billing → 403 (SC-003)

## Phase 5: User Story 2 - Registro de clientes (P2)

- [ ] T018 [US2] `RegistroClienteForm` (nombre, email, contraseña ×2, sin `rol`) en `core/forms.py`
- [ ] T019 [US2] `RegistroView` que crea `User` + `Usuario(rol=cliente)` en una transacción e inicia la sesión
- [ ] T020 [P] [US2] Plantilla `templates/core/registro.html` y ruta `registro/`
- [ ] T021 [US2] Tests: registro correcto, email repetido con otras mayúsculas, contraseña débil, intento de enviar `rol=admin` en el POST

## Phase 6: Polish

- [ ] T022 Comprobar que el formulario de `UsuarioAdmin` ya no muestra `contrasena` y añadir `user` como solo lectura
- [ ] T023 Enlaces de login/registro en la portada (`templates/common/home.html`)
- [ ] T024 `python manage.py test` en verde y revisión con la constitución

## Dependencias

- Phase 2 bloquea todas las historias.
- US1 va antes que US3 (los tests de US3 necesitan iniciar sesión).
- US2 es independiente de US3.
- La spec OpenSpec `add-registro-progreso-cliente` usará la sesión de US1 para saber qué cliente registra.
