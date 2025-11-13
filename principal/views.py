from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from .models import Producto
from .forms import ProductoForm
from django.contrib.auth.decorators import login_required

# Create your views here.


from .models import Producto

def inicio(request):
    productos = Producto.objects.all()
    return render(request, 'principal/inicio.html', {'productos': productos})


from django.shortcuts import render, get_object_or_404
from .models import Producto


def producto_detalle(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    return render(request, 'principal/producto_detalle.html', {'producto': producto})

from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'principal/signup.html', {'form': form})

from django.shortcuts import render
from .models import Producto, Categoria

def productos_list(request):
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()

    # Filtro por categoría
    categoria_id = request.GET.get('categoria')
    if categoria_id:
        productos = productos.filter(categorias__id=categoria_id)

    # Búsqueda por nombre
    query = request.GET.get('q')
    if query:
        productos = productos.filter(nombre__icontains=query)

    return render(request, 'principal/productos_list.html', {
        'productos': productos,
        'categorias': categorias
    })

@login_required
def producto_crear(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('productos_list')
    else:
        form = ProductoForm()
    return render(request, 'principal/producto_form.html', {'form': form})

@login_required
def producto_editar(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('productos_list')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'principal/producto_form.html', {'form': form})

@login_required
def producto_eliminar(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        return redirect('productos_list')
    return render(request, 'principal/producto_confirm_delete.html', {'producto': producto})


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Categoria
from .forms import CategoriaForm

@login_required
def categorias_list(request):
    categorias = Categoria.objects.all()
    return render(request, 'principal/categorias_list.html', {'categorias': categorias})

@login_required
def categoria_crear(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categorias_list')
    else:
        form = CategoriaForm()
    return render(request, 'principal/categoria_form.html', {'form': form})

@login_required
def categoria_editar(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('categorias_list')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'principal/categoria_form.html', {'form': form})

@login_required
def categoria_eliminar(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        categoria.delete()
        return redirect('categorias_list')
    return render(request, 'principal/categoria_confirm_delete.html', {'categoria': categoria})
