from django.views.generic import ListView, DetailView
from .models import Cliente, Factura, Cobro
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView
from .models import Cliente, Factura, Cobro

# UD3.7a
class ClienteListView(ListView):
    model = Cliente
    template_name = 'billing/cliente_list.html'
    # UD3.8b 
    paginate_by = 3

# UD3.7a
class ClienteDetailView(DetailView):
    model = Cliente
    template_name = 'billing/cliente_detail.html'

# UD3.7a
class FacturaListView(ListView):
    model = Factura
    template_name = 'billing/factura_list.html'
    # UD3.8b
    paginate_by = 3

# UD3.7a
class FacturaDetailView(DetailView):
    model = Factura
    template_name = 'billing/factura_detail.html'

# UD3.7a
class CobroListView(ListView):
    model = Cobro
    template_name = 'billing/cobro_list.html'
    # UD3.8b
    paginate_by = 3

# UD3.7a
class CobroDetailView(DetailView):
    model = Cobro
    template_name = 'billing/cobro_detail.html'

# UD4.2a
class ClienteCreateView(CreateView):
    model = Cliente
    fields = '__all__'
    template_name = 'common/base_create_update.html'
    # UD4.2c
    titulo_creacion = "Crear nuevo cliente"
    titulo_actualizacion = None
    url_borrado = None

    def get_success_url(self):
        return reverse_lazy('cliente_update', kwargs={'pk': self.object.id})

# UD4.2a
class ClienteUpdateView(UpdateView):
    model = Cliente
    fields = '__all__'
    template_name = 'common/base_create_update.html'
    # UD4.2c
    titulo_creacion = None
    titulo_actualizacion = "Actualizar cliente"
    url_borrado = 'cliente_delete'

    def get_success_url(self):
        return reverse_lazy('cliente_update', kwargs={'pk': self.object.id})


# UD4.2a
class FacturaCreateView(CreateView):
    model = Factura
    fields = '__all__'
    template_name = 'common/base_create_update.html'
    # UD4.2c
    titulo_creacion = "Crear nueva factura"
    titulo_actualizacion = None
    url_borrado = None

    def get_success_url(self):
        return reverse_lazy('factura_update', kwargs={'pk': self.object.id})

# UD4.2a
class FacturaUpdateView(UpdateView):
    model = Factura
    fields = '__all__'
    template_name = 'common/base_create_update.html'
    # UD4.2c
    titulo_creacion = None
    titulo_actualizacion = "Actualizar factura"
    url_borrado = 'factura_delete'

    def get_success_url(self):
        return reverse_lazy('factura_update', kwargs={'pk': self.object.id})

# UD4.2a
class CobroCreateView(CreateView):
    model = Cobro
    fields = '__all__'
    template_name = 'common/base_create_update.html'
    # UD4.2c
    titulo_creacion = "Registrar nuevo cobro"
    titulo_actualizacion = None
    url_borrado = None

    def get_success_url(self):
        return reverse_lazy('cobro_update', kwargs={'pk': self.object.id})

# UD4.2a
class CobroUpdateView(UpdateView):
    model = Cobro
    fields = '__all__'
    template_name = 'common/base_create_update.html'
    # UD4.2c
    titulo_creacion = None
    titulo_actualizacion = "Actualizar cobro"
    url_borrado = 'cobro_delete'

    def get_success_url(self):
        return reverse_lazy('cobro_update', kwargs={'pk': self.object.id})