## 1. URLs
- [ ] 1.1 Añadir a `billing/urls.py` las rutas `<modelo>_create/`, `<modelo>_update/<int:pk>/` y `<modelo>_delete/<int:pk>/` para cliente, factura y cobro
- [ ] 1.2 Sustituir en `checkfit/urls.py` las rutas de billing repetidas por `path('', include('billing.urls'))`

## 2. Modelos y validaciones
- [ ] 2.1 `Factura.total`: `MinValueValidator(0)`
- [ ] 2.2 `Cobro.importe`: `MinValueValidator(Decimal('0.01'))`
- [ ] 2.3 `Cobro.clean()`: la suma de cobros de la factura (sin contar el propio cobro si se está editando) más el importe no supera `factura.total`
- [ ] 2.4 Generar la migración de `billing`

## 3. Vistas
- [ ] 3.1 Revisar `ClienteCreateView`/`UpdateView`, `FacturaCreateView`/`UpdateView` y `CobroCreateView`/`UpdateView` (ya existen) y añadir `SuccessMessageMixin`
- [ ] 3.2 Crear `ClienteDeleteView`, `FacturaDeleteView` y `CobroDeleteView` con `success_url` al listado
- [ ] 3.3 En las vistas de borrado, capturar `ProtectedError` en `form_valid()`, mostrar un mensaje de error y redirigir al detalle

## 4. Plantillas
- [ ] 4.1 Crear `templates/common/base_create_update.html` (título según `view.titulo_creacion` / `view.titulo_actualizacion`, botón borrar si `view.url_borrado`)
- [ ] 4.2 Crear `templates/common/base_confirm_delete.html`
- [ ] 4.3 Añadir los botones Nuevo/Editar/Borrar en `billing/*_list.html` y `billing/*_detail.html`

## 5. Tests (`billing/tests.py`)
- [ ] 5.1 Crear, editar y borrar un cliente sin facturas
- [ ] 5.2 Borrar un cliente con facturas → mensaje de error, el cliente sigue existiendo
- [ ] 5.3 NIF o email duplicado → error de formulario
- [ ] 5.4 Cobro con importe 0 o negativo → error
- [ ] 5.5 Cobro que supera el pendiente de la factura → error
- [ ] 5.6 Editar un cobro sin cambiar el importe no falla por la regla del pendiente

## 6. Cierre
- [ ] 6.1 `python manage.py test billing` en verde
- [ ] 6.2 Archivar el cambio y fusionar el delta en `specs/facturacion/spec.md`
