# Implementation Plan: Notificaciones de la rutina del día

**Branch**: `002-notificaciones-rutina` | **Date**: 2026-12-16 | **Spec**: [spec.md](./spec.md)

## Summary

Los días de cada rutina se guardan en un modelo nuevo `DiaRutina`. Un comando de gestión de
Django (`python manage.py generar_notificaciones`), que se lanza una vez al día, crea las
`Notificacion` de ese día con `bulk_create(ignore_conflicts=True)` y una restricción única,
así que es idempotente. Un *context processor* pone el número de avisos sin leer en todas las
plantillas.

## Technical Context

**Language/Version**: Python 3.12
**Primary Dependencies**: Django 5.2 (comandos de gestión, `bulk_create`, context processors)
**Storage**: SQLite; tablas nuevas `core_diarutina` y `core_notificacion`
**Testing**: `django.test.TestCase`, `call_command('generar_notificaciones')` y
`unittest.mock.patch` sobre `timezone.localdate` para fijar el día
**Target Platform**: contenedor Docker (Linux) + cron
**Project Type**: web monolítica con plantillas Django
**Performance Goals**: generación diaria en menos de 5 s con 1.000 clientes (SC-003)
**Constraints**: "hoy" en `Europe/Madrid` (`timezone.localdate()`, ya configurado en `settings.py`)
**Scale/Scope**: un club o entrenador, como mucho miles de clientes

## Constitution Check

| Principio | Cumple | Cómo |
|-----------|--------|------|
| I. Datos de cada cliente | ✅ | Todas las consultas filtran por `usuario=request.user.usuario`; marcar como leída usa `get_object_or_404(..., usuario=...)` |
| II. Usar Django | ✅ | Comando de gestión + cron, sin dependencias nuevas (ver *Complexity Tracking*) |
| III. Test por requisito | ✅ | Tests por FR y por caso límite en `core/tests.py` |
| IV. Sin contraseñas en claro | n/a | — |
| V. Coherencia | ✅ | Modelos con `verbose_name`/`ordering`; URLs `notificacion_list/` y `notificacion_leida/<pk>/` |

## Decisiones técnicas

### D1. Días de la rutina: modelo `DiaRutina`
```python
class DiaRutina(models.Model):
    class Dia(models.IntegerChoices):   # mismo valor que date.weekday()
        LUNES = 0; MARTES = 1; MIERCOLES = 2; JUEVES = 3
        VIERNES = 4; SABADO = 5; DOMINGO = 6
    rutina = models.ForeignKey(Rutina, on_delete=models.CASCADE, related_name='dias')
    dia = models.IntegerField(choices=Dia.choices)
    class Meta:
        unique_together = (('rutina', 'dia'),)
```
Usar el mismo número que `date.weekday()` permite filtrar con
`Rutina.objects.filter(dias__dia=hoy.weekday())`. Se edita como `TabularInline` en
`RutinaAdmin`.

### D2. Modelo `Notificacion`
Campos: `usuario` (FK `Usuario`, CASCADE), `rutina` (FK `Rutina`, CASCADE, para el caso
límite de rutina borrada), `mensaje`, `fecha` (`DateField`), `leida` (bool, por defecto
`False`), `creada` (`DateTimeField`, por defecto ahora).
`unique_together = (('usuario', 'rutina', 'fecha'),)` garantiza que no haya duplicados (FR-003).

### D3. Generación: comando de gestión
`core/management/commands/generar_notificaciones.py`:
1. `hoy = timezone.localdate()`
2. `rutinas = Rutina.objects.filter(dias__dia=hoy.weekday(), cliente__rol='cliente').select_related('cliente')`
3. `Notificacion.objects.bulk_create([...], ignore_conflicts=True)` → una sola consulta de
   inserción, idempotente.
4. Borrar las leídas con `fecha < hoy - 30 días` (FR-008).
5. Mostrar cuántas se han creado y cuántas se han borrado.

### D4. Programación diaria
Cron dentro del contenedor (o un servicio `scheduler` en `docker-compose.yml`) que ejecuta
`python manage.py generar_notificaciones` a las 06:00 `Europe/Madrid`. Si un día no se
ejecuta, no se recupera (caso límite de la spec).

### D5. Mostrar los avisos
- Context processor `core.context_processors.notificaciones` → `num_notificaciones_sin_leer`
  (0 si no hay sesión); se registra en `TEMPLATES['OPTIONS']['context_processors']`.
- `PanelView.get_context_data()` añade `notificaciones_hoy`.
- `NotificacionListView` (paginada, 10 por página) y `MarcarLeidaView` (solo POST, redirige
  a la página anterior).

## Project Structure

```
Check&Fit/checkfit/
├── checkfit/settings.py                     # context processor
├── core/
│   ├── models.py                            # DiaRutina, Notificacion
│   ├── migrations/000X_diarutina_notificacion.py
│   ├── admin.py                             # DiaRutinaInline en RutinaAdmin, NotificacionAdmin
│   ├── context_processors.py
│   ├── management/commands/generar_notificaciones.py
│   ├── views.py                             # NotificacionListView, MarcarLeidaView
│   ├── urls.py
│   └── tests.py
├── common/views.py                          # PanelView con notificaciones_hoy
├── templates/
│   ├── common/panel.html                    # bloque "Hoy toca"
│   ├── common/header.html                   # contador de no leídas
│   └── core/notificacion_list.html
└── docker-compose.yml                       # servicio/cron diario
```

## Complexity Tracking

| Desviación | Por qué | Alternativa descartada |
|------------|---------|------------------------|
| No se usa APScheduler (mencionado en el README) | Un comando de gestión + cron hace lo mismo sin dependencia nueva (principio II) y se puede probar con `call_command` | APScheduler dentro del proceso web: con varios workers la tarea se ejecutaría varias veces |
