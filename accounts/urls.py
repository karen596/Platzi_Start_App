from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    # URLs de la API de autenticación
    path('api/register/', views.register_view, name='api_register'),
    path('api/check-username/', views.check_username_api, name='api_check_username'),

    # La corrección está aquí: el nombre debe ser 'login', no 'accounts:login'
    path('login/', views.login_view, name='login'),
    
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
]
