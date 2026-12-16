# Design: Registro de progreso del cliente

## Context
`RegistroEntreno` ya existe y tiene datos. El cambio añade escritura desde la web sin romper
los listados actuales ni las migraciones.

## Decisions

### 1. Validación en `Model.clean()` además del formulario
La regla "el ejercicio pertenece a una rutina del cliente" se comprueba en
`RegistroEntreno.clean()`: `self.ejercicio.rutina.cliente_id == self.cliente_id`.
Así se aplica igual desde el formulario web y desde el admin, que llama a `full_clean()`.

### 2. Validadores de campo con migración
- `peso_levantado`: `MinValueValidator(0)` (0 es válido para ejercicios con peso corporal).
- `repeticiones`: `MinValueValidator(1)`.
Los validadores de Django no cambian el esquema, pero generan una migración de estado; se
incluye para que `makemigrations --check` quede limpio.

### 3. `CreateView` con `ModelForm` propio
`RegistroEntrenoForm` con los campos `cliente`, `ejercicio`, `peso_levantado`,
`repeticiones` y `fecha`. El desplegable de ejercicios se limita a los de las rutinas del
cliente cuando el cliente ya está elegido (parámetro `?cliente=` o datos del POST).

### 4. Duplicados
`unique_together (cliente, ejercicio, fecha)` ya lo valida `ModelForm` en
`validate_unique()`, que devuelve un error de formulario en lugar de un `IntegrityError`.

### 5. Progreso por ejercicio
Nueva vista `ProgresoEjercicioView` (`/progreso/<cliente_id>/<ejercicio_id>/`) que hace una
sola consulta ordenada por fecha y calcula en la vista la mejor marca (`Max('peso_levantado')`).
Por ahora no hay gráficas, solo una tabla.

## Risks / Trade-offs
- Sin login, cualquiera puede registrar progreso de cualquier cliente. Es aceptable en
  desarrollo; el cambio deja un `TODO` que se cierra con la spec `001-login-registro-roles`.
- Puede haber registros antiguos que no cumplan las nuevas reglas. Los validadores solo
  actúan al guardar, así que los datos existentes no se modifican.
