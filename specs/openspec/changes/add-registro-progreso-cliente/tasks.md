## 1. Modelo y validaciones
- [ ] 1.1 Añadir `MinValueValidator(0)` a `peso_levantado` y `MinValueValidator(1)` a `repeticiones` en `core/models.py`
- [ ] 1.2 Implementar `RegistroEntreno.clean()`: ejercicio de una rutina del cliente y fecha no futura
- [ ] 1.3 Generar la migración (`python manage.py makemigrations core`)

## 2. Formulario y vistas
- [ ] 2.1 Crear `core/forms.py` con `RegistroEntrenoForm` y el filtro de ejercicios por cliente
- [ ] 2.2 Crear `RegistroEntrenoCreateView` que redirija al detalle del registro creado
- [ ] 2.3 Añadir los filtros `?cliente=` y `?ejercicio=` en `RegistroEntrenoListView.get_queryset()`
- [ ] 2.4 Crear `ProgresoEjercicioView`
- [ ] 2.5 Registrar las rutas `registroentreno_create/` y `progreso/<int:cliente_id>/<int:ejercicio_id>/` en `core/urls.py`

## 3. Plantillas
- [ ] 3.1 Crear `templates/core/registroentreno_form.html`
- [ ] 3.2 Crear `templates/core/progreso_ejercicio.html`
- [ ] 3.3 Añadir el botón "Nuevo registro" en `registroentreno_list.html`
- [ ] 3.4 Borrar las plantillas duplicadas `core/resgistroentreno_list.html` y `core/resgistroentreno_detail.html`

## 4. Tests (`core/tests.py`)
- [ ] 4.1 Test: alta correcta
- [ ] 4.2 Test: ejercicio de otro cliente → error de formulario
- [ ] 4.3 Test: peso negativo, 0 repeticiones y fecha futura → error
- [ ] 4.4 Test: registro duplicado → error de formulario, no error 500
- [ ] 4.5 Test: filtro del listado por cliente
- [ ] 4.6 Test: mejor marca en la vista de progreso

## 5. Cierre
- [ ] 5.1 `python manage.py test core` en verde
- [ ] 5.2 Archivar el cambio y fusionar el delta en `specs/registro-entrenos/spec.md`
