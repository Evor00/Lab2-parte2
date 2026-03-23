from django.shortcuts import render, redirect, get_object_or_404
from .models import Usuario

# 1. Vista Principal (Tabla y Creación)
def home(request):
    # Lógica para Crear (cuando se envía el formulario)
    if request.method == "POST":
        nombre = request.POST.get('nombre')
        email = request.POST.get('email')
        if nombre and email:
            Usuario.objects.create(nombre=nombre, email=email)
            return redirect('home')

    # Lógica para Leer (obtenemos todos de Postgres)
    usuarios = Usuario.objects.all().order_by('-id') # Más nuevos primero
    return render(request, 'home.html', {'usuarios': usuarios})

# 2. Vista para Eliminar
def eliminar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    usuario.delete()
    return redirect('home')

# 3. Vista para Editar (abre una página separada para esto)
def editar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    
    if request.method == "POST":
        usuario.nombre = request.POST.get('nombre')
        usuario.email = request.POST.get('email')
        usuario.save()
        return redirect('home')
        
    return render(request, 'editar.html', {'usuario': usuario})