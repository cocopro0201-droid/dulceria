from django.urls import path
from .views import (ProductoListView, ProductoCreateView,
                    ProductoUpdateView, ProductoDeleteView)

urlpatterns = [
    path("", ProductoListView.as_view(), name="producto_lista"),
    path("producto/nuevo/", ProductoCreateView.as_view(), name="producto_crear"),
    path("producto/<int:pk>/editar/", ProductoUpdateView.as_view(), name="producto_editar"),
    path("producto/<int:pk>/eliminar/", ProductoDeleteView.as_view(), name="producto_eliminar"),
]