from django.contrib import admin
from .models import Producto, Categoria
from django.contrib import admin
from .models import Producto, Categoria




@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'porciones')
    search_fields = ('nombre',)
    list_filter = ('categorias',)
    ordering = ('nombre',)

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
