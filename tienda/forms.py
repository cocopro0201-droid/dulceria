from django import forms
from .models import Producto


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ["nombre", "categoria", "precio", "stock", "codigo_barras",
                  "presentacion", "fecha_caducidad", "imagen"]
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "categoria": forms.Select(attrs={"class": "form-select"}),
            "precio": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "stock": forms.NumberInput(attrs={"class": "form-control"}),
            "codigo_barras": forms.TextInput(attrs={"class": "form-control"}),
            "presentacion": forms.TextInput(attrs={"class": "form-control"}),
            "fecha_caducidad": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}, format="%Y-%m-%d"
            ),
            "imagen": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }