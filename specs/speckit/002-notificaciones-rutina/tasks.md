# Tasks: Notificaciones de la rutina del día

**Input**: [spec.md](./spec.md) y [plan.md](./plan.md)
**Prerrequisito**: `001-login-registro-roles` terminado (hace falta `request.user.usuario`)
**Formato**: `[ID] [P?] [Historia] Descripción` — `[P]` = se puede hacer en paralelo (archivos distintos)

## Phase 1: Setup

- [ ] T001 Crear los paquetes `core/management/__init__.py` y `core/management/commands/__init__.py`

## Phase 2: Foundational (bloquea las historias)

- [ ] T002 Modelos `DiaRutina` y `Notificacion` en `core/models.py` (con `verbose_name`, `ordering` y `__str__`)
- [ ] T003 Migración `python manage.py makemigrations core`
- [ ] T004 [P] Registrar `NotificacionAdmin` en `core/admin.py`

## Phase 3: User Story 3 - Días de cada rutina (P1)

- [ ] T005 [US3] `DiaRutinaInline` (`TabularInline`) en `RutinaAdmin`
- [ ] T006 [P] [US3] Mostrar los días en `templates/core/rutina_detail.html`
- [ ] T007 [US3] Tests: rutina con lunes y jueves; día repetido rechazado por `unique_together`

## Phase 4: User Story 1 - Aviso de la rutina de hoy (P1) 🎯 MVP

- [ ] T008 [US1] Comando `core/management/commands/generar_notificaciones.py` (plan D3)
- [ ] T009 [US1] Tests del comando con el día fijado (`patch` de `timezone.localdate`): lunes con aviso, martes sin aviso, dos rutinas el mismo día, rutina sin días, usuario con rol entrenador
- [ ] T010 [US1] Test: ejecutar el comando 2 veces da el mismo número de notificaciones (SC-002)
- [ ] T011 [US1] Test: a las 00:30 en Madrid (23:30 UTC del día anterior) se usa el día de Madrid
- [ ] T012 [US1] `PanelView.get_context_data()` con `notificaciones_hoy` (`common/views.py`)
- [ ] T013 [P] [US1] Bloque "Hoy toca: …" en `templates/common/panel.html`
- [ ] T014 [US1] Test: el panel del cliente muestra su aviso y no el de otro cliente
- [ ] T015 [US1] Test de rendimiento: 1.000 clientes generados en menos de 5 s (SC-003)

## Phase 5: User Story 2 - Marcar como leídos (P2)

- [ ] T016 [US2] `core/context_processors.py` con `num_notificaciones_sin_leer` y registro en `settings.py`
- [ ] T017 [P] [US2] Contador en `templates/common/header.html`
- [ ] T018 [US2] `NotificacionListView` (10 por página) y `MarcarLeidaView` (solo POST) + rutas en `core/urls.py`
- [ ] T019 [P] [US2] Plantilla `templates/core/notificacion_list.html`
- [ ] T020 [US2] Tests: contador, marcar como leída, notificación de otro cliente → 404, GET a marcar leída → 405

## Phase 6: Polish

- [ ] T021 Borrado de leídas con más de 30 días en el comando + test (FR-008)
- [ ] T022 Programar el comando a diario a las 06:00 en `docker-compose.yml` (plan D4)
- [ ] T023 `python manage.py test` en verde y revisión con la constitución

## Dependencias

- Phase 2 bloquea todas las historias.
- US3 va antes que US1 (sin días no hay avisos).
- US2 necesita notificaciones creadas (US1).
