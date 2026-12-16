# Implementation Plan: Login, registro y permisos por rol

**Branch**: `001-login-registro-roles` | **Date**: 2026-12-16 | **Spec**: [spec.md](./spec.md)

## Summary

Se usa `django.contrib.auth` (ya está en `INSTALLED_APPS`) para la sesión y el cifrado de
contraseñas. `core.Usuario` se enlaza con `auth.User` mediante un `OneToOneField` y pierde el
campo `contrasena`. El rol pasa a ser `TextChoices`. Las vistas se protegen con
`LoginRequiredMixin` y un mixin propio que filtra el queryset según el rol.

## Technical Context

**Language/Version**: Python 3.12
**Primary Dependencies**: Django 5.2 (`django.contrib.auth`, vistas genéricas)
**Storage**: SQLite (`db.sqlite3`)
**Testing**: `django.test.TestCase` + `self.client`
**Target Platform**: contenedor Docker (Linux)
**Project Type**: web monolítica con plantillas Django
**Performance Goals**: sin requisitos especiales; el filtrado por rol se hace en una sola consulta
**Constraints**: no romper los datos existentes de `Usuario` y sus relaciones (`Entrenador`,
`Rutina`, `RegistroEntreno` usan `PROTECT`)
**Scale/Scope**: un club o entrenador, cientos de usuarios

## Constitution Check

| Principio | Cumple | Cómo |
|-----------|--------|------|
| I. Datos de cada cliente | ✅ | `RolQuerysetMixin` filtra el queryset; un detalle ajeno da 404 |
| II. Usar Django | ✅ | `LoginView`, `LogoutView`, `UserCreationForm`, hashers y validadores de contraseña de Django |
| III. Test por requisito | ✅ | Cada FR y caso límite tiene un test en `core/tests.py` (ver tasks) |
| IV. Sin contraseñas en claro | ✅ | Migración de datos que cifra con `make_password` y elimina `contrasena` |
| V. Coherencia | ✅ | URLs `login/`, `logout/`, `registro/`; plantillas en `templates/core/` |

## Decisiones técnicas

### D1. `OneToOneField` en lugar de un `AUTH_USER_MODEL` personalizado
Cambiar `AUTH_USER_MODEL` con migraciones ya aplicadas en Django es delicado. Enlazar
`Usuario.user = OneToOneField(settings.AUTH_USER_MODEL)` mantiene las FK actuales hacia
`Usuario` y permite usar todo `contrib.auth`.

### D2. Email como `username`
`auth.User.username` = email en minúsculas. El formulario de login muestra "Email" y pasa el
valor a minúsculas antes de autenticar (FR-008). No hace falta un backend de autenticación
propio.

### D3. Migración en tres pasos
1. Añadir `Usuario.user` con `null=True`.
2. `RunPython`: por cada `Usuario` crear un `User(username=email.lower(), email=email.lower())`
   con `password=make_password(contrasena)` y enlazarlo.
3. Hacer `user` obligatorio y eliminar `contrasena`.

### D4. Rol con `TextChoices`
```python
class Rol(models.TextChoices):
    ADMIN = 'admin', 'Administrador'
    ENTRENADOR = 'entrenador', 'Entrenador'
    CLIENTE = 'cliente', 'Cliente'
```
Antes de aplicar `choices`, la migración de datos pasa los valores existentes a minúsculas y
asigna `cliente` a los que no coincidan (se listan en la salida de la migración).

### D5. Autorización
- `LoginRequiredMixin` en todas las vistas de `core`, `billing` y `PanelView`.
- `RolQuerysetMixin.get_queryset()`:
  - admin → todo;
  - entrenador → `Rutina.objects.filter(entrenador__usuario=usuario)` y los clientes,
    ejercicios y registros relacionados;
  - cliente → `filter(cliente=usuario)` (o `rutina__cliente` en `Ejercicio`).
  Como `DetailView` usa `get_queryset()`, un objeto ajeno da 404 sin código extra.
- `SoloAdminMixin(UserPassesTestMixin)` en `billing` → 403.

### D6. Configuración
`LOGIN_URL = 'login'`, `LOGIN_REDIRECT_URL = 'panel'`, `LOGOUT_REDIRECT_URL = 'home'`.
`LoginView` ya comprueba que `next` sea del mismo host (caso límite de redirección externa).

## Project Structure

```
Check&Fit/checkfit/
├── checkfit/settings.py        # LOGIN_URL, LOGIN_REDIRECT_URL, LOGOUT_REDIRECT_URL
├── checkfit/urls.py            # (sin cambios de rutas, solo include)
├── core/
│   ├── models.py               # Usuario.user, Usuario.Rol, sin contrasena
│   ├── migrations/000X_*.py    # 3 migraciones (D3)
│   ├── forms.py                # EmailAuthenticationForm, RegistroClienteForm
│   ├── mixins.py               # RolQuerysetMixin, SoloAdminMixin
│   ├── views.py                # LoginView, RegistroView y mixins en las vistas
│   ├── urls.py                 # login/, logout/, registro/
│   └── tests.py
├── billing/views.py            # LoginRequiredMixin + SoloAdminMixin
└── templates/
    ├── core/login.html
    ├── core/registro.html
    └── common/header.html      # nombre del usuario + botón cerrar sesión
```

## Complexity Tracking

Sin incumplimientos de la constitución.
