# Check&Fit Constitution

## Core Principles

### I. Datos de cada cliente, solo para quien corresponde
Un cliente solo puede ver y modificar sus propios datos (rutinas, registros, notificaciones).
Un entrenador solo ve a los clientes a los que ha asignado rutinas. El administrador ve todo.
Toda vista que muestre datos personales DEBE filtrar por el usuario con la sesión iniciada;
no basta con ocultar enlaces.

### II. Usar Django antes que reinventar
Se usan las piezas que trae Django (`django.contrib.auth`, vistas genéricas, `messages`,
formularios, validadores, migraciones) antes de escribir código propio. No se añade una
dependencia nueva si Django ya lo resuelve.

### III. Cada requisito tiene un test (NO NEGOCIABLE)
Cada requisito funcional y cada caso límite de una spec tiene al menos un test en
`<app>/tests.py` con `django.test.TestCase`. Una funcionalidad no está terminada si
`python manage.py test` no pasa.

### IV. Nunca contraseñas en claro
Las contraseñas se guardan siempre con el hasher de Django (PBKDF2 por defecto). Ningún
formulario, log ni plantilla muestra una contraseña.

### V. Sencillez y coherencia con el código existente
Se mantienen las convenciones actuales: nombres en español, URLs `<modelo>_<accion>/`,
plantillas en `templates/<app>/`, `verbose_name` y `ordering` en todos los modelos.
Primero la solución más simple que cumpla la spec.

## Restricciones técnicas
- Python 3.12, Django 5.2, SQLite en desarrollo.
- Idioma `es`, zona horaria `Europe/Madrid`.
- La aplicación se ejecuta con Docker (`Check&Fit/Dockerfile`).

## Flujo de desarrollo
1. `spec.md` (qué y por qué) → revisión.
2. `plan.md` (cómo) → comprobar que cumple esta constitución.
3. `tasks.md` → implementar en commits pequeños, con los tests antes o junto al código.
4. Los cambios de una spec se hacen en su propia rama `###-nombre-funcionalidad`.

## Governance
Esta constitución está por encima de cualquier spec o plan. Si un plan la incumple, se
justifica en la sección *Complexity Tracking* del plan o se cambia el plan.

**Version**: 1.0.0 | **Ratified**: 2026-12-16 | **Last Amended**: 2026-12-16
