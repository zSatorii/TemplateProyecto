from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import Usuario


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('usuario')
        password = request.POST.get('contraseña')

        # Si usas el modelo Usuario propio solo como tabla, y no como auth,
        # adapta esta parte a tu sistema real de autenticación.
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('monitoreo:dashboard')
        messages.error(request, 'Usuario o contraseña incorrectos')

    return render(request, 'usuarios/login.html')


def logout_view(request):
    logout(request)
    return redirect('usuarios:login')


def usuario_list(request):
    usuarios = Usuario.objects.select_related('rol').all()
    return render(request, 'usuarios/usuario_list.html', {'usuarios': usuarios})
