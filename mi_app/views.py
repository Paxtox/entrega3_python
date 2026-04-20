from django.shortcuts import render
from .models import Producto, Proveedor

def inicio(request):
    return render(request, 'mi_app/inicio.html')

def productos(request):
    lista = Producto.objects.all()
    return render(request, 'mi_app/productos.html', {'productos': lista})

def proveedores(request):
    lista = Proveedor.objects.all()
    return render(request, 'mi_app/proveedores.html', {'proveedores': lista})