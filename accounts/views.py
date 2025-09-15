# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.http import JsonResponse
import json

# Vista para la página de inicio de sesión
def login_view(request):
    # Si el usuario ya está autenticado, redirige a la lista de productos.
    if request.user.is_authenticated:
        return redirect('products:product_list')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Has iniciado sesión exitosamente.')
            return redirect('products:product_list')
        else:
            messages.error(request, 'Credenciales inválidas. Inténtalo de nuevo.')

    return render(request, 'accounts/login.html')

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login

# Vista para la página de registro
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, 'Registro exitoso. Has iniciado sesión.')
            return redirect('products:product_list')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

# Vista para cerrar sesión
def logout_view(request):
    logout(request)
    messages.success(request, 'Has cerrado sesión exitosamente.')
    return redirect('accounts:login')  # Correction here: 'accounts:login'

# Vista del perfil de usuario (ejemplo, puede ser más compleja)
def profile(request):
    if not request.user.is_authenticated:
        return redirect('accounts:login')  # Correction here: 'accounts:login'
    return render(request, 'accounts/profile.html')

# API endpoint para verificar si un nombre de usuario ya existe
def check_username_api(request):
    """
    API endpoint to check if a username already exists.
    Returns a JSON response.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            if username:
                is_taken = User.objects.filter(username=username).exists()
                return JsonResponse({'is_taken': is_taken})
        except json.JSONDecodeError:
            return JsonResponse({'is_taken': True, 'error': 'Invalid JSON'}, status=400)
    
    return JsonResponse({'is_taken': True, 'error': 'Invalid request method'}, status=400)