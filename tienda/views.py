from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .forms import ProductoForm
from .models import Producto


class ProductoListView(ListView):
    model = Producto
    template_name = "tienda/lista.html"
    context_object_name = "productos"
    paginate_by = 6

    def get_queryset(self):
        queryset = Producto.objects.select_related("categoria").order_by("nombre")
        q = self.request.GET.get("q", "").strip()
        if q:
            queryset = queryset.filter(
                Q(nombre__icontains=q)
                | Q(codigo_barras__icontains=q)
                | Q(categoria__nombre__icontains=q)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["q"] = self.request.GET.get("q", "").strip()
        return context


class ProductoCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = "tienda/producto_form.html"
    success_url = reverse_lazy("producto_lista")
    success_message = "Producto creado correctamente."


class ProductoUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = "tienda/producto_form.html"
    success_url = reverse_lazy("producto_lista")
    success_message = "Producto actualizado correctamente."


class ProductoDeleteView(LoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Producto
    template_name = "tienda/producto_confirm_delete.html"
    success_url = reverse_lazy("producto_lista")
    success_message = "Producto eliminado correctamente."