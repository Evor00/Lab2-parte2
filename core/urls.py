from django.contrib import admin
from django.urls import path
from usuarios.views import home, eliminar_usuario, editar_usuario # Importamos las futuras vistas

urlpatterns = [
    path('admin/', admin.site.urls),
    # Nuevas rutas para el CRUD visual
    path('', home, name='home'),
    path('eliminar/<int:id>/', eliminar_usuario, name='eliminar'),
    path('editar/<int:id>/', editar_usuario, name='editar'),
]