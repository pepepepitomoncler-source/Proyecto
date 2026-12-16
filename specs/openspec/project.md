# Project Context

## Purpose
Check&Fit es una aplicación web para entrenadores personales y clubes deportivos (por ejemplo,
de boxeo). Sirve para gestionar clientes, crear y asignar rutinas, seguir el progreso de cada
cliente y llevar la facturación.

## Tech Stack
- Python 3.12 + Django 5.2 (vistas basadas en clase: `ListView`, `DetailView`, `CreateView`...)
- SQLite (`Check&Fit/checkfit/db.sqlite3`) en desarrollo
- Plantillas Django con Bootstrap (`templates/common/base.html`)
- Docker (`Check&Fit/Dockerfile`, `docker-compose.yml`)

## Project Conventions

### Code Style
- Nombres de modelos, campos y vistas en español (`Rutina`, `peso_levantado`, `RutinaListView`).
- Cada modelo define `verbose_name`, `verbose_name_plural`, `ordering` y `__str__`.
- Comentarios con la referencia de la unidad didáctica (`# UD3.7.a`).

### Architecture Patterns
- Apps: `common` (portada y panel), `core` (usuarios, entrenadores, rutinas, ejercicios,
  registros de entreno) y `billing` (clientes, facturas, cobros).
- URLs con el patrón `<modelo>_list/` y `<modelo>_detail/<pk>/`, y nombre igual a la ruta.
- Plantillas en `templates/<app>/<modelo>_<accion>.html`.
- Listados paginados (`paginate_by`) con `common/paginacion.html`.

### Testing Strategy
- `django.test.TestCase` en `<app>/tests.py`. Cada escenario de una spec debe tener al menos
  un test.

### Git Workflow
- Commits pequeños y descriptivos en español; un cambio de OpenSpec, un grupo de commits.

## Domain Context
- `Usuario.rol` distingue administrador, entrenador y cliente.
- Una `Rutina` pertenece a un cliente (`Usuario`) y la crea un `Entrenador`.
- Un `Ejercicio` pertenece a una `Rutina` (si se borra la rutina, se borran sus ejercicios).
- Un `RegistroEntreno` guarda lo que un cliente ha levantado en un ejercicio en una fecha.

## Important Constraints
- Las relaciones usan `on_delete=PROTECT` salvo `Ejercicio → Rutina` (`CASCADE`): no se puede
  borrar un objeto que tenga dependencias.
- Zona horaria `Europe/Madrid`, idioma `es`.
