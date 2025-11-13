from django.urls import path
from .views import inicio, productos_list, producto_detalle
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', inicio, name='inicio'),
    path('productos/', productos_list, name='productos_list'),
    path('producto/<int:pk>/', producto_detalle, name='producto_detalle'),
    path('producto/<int:pk>/editar/', views.producto_editar, name='producto_editar'),
    path('producto/<int:pk>/eliminar/', views.producto_eliminar, name='producto_eliminar'),
    path('login/', auth_views.LoginView.as_view(template_name='principal/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='inicio'), name='logout'),
    path('signup/', views.signup, name='signup'),
    path('producto/crear/', views.producto_crear, name='producto_crear'),
    path('categorias/', views.categorias_list, name='categorias_list'),
    path('categorias/crear/', views.categoria_crear, name='categoria_crear'),
    path('categorias/<int:pk>/editar/', views.categoria_editar, name='categoria_editar'),
    path('categorias/<int:pk>/eliminar/', views.categoria_eliminar, name='categoria_eliminar'),# ← ESTA ES LA QUE FALTABA
]

