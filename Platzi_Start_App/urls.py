"""
URL configuration for Platzi_Start_App project.
"""
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from accounts import views as accounts_views
from accounts.views import login_view 
# Vista temporal para la página de inicio (actualizada)
def home_view(request):
    return HttpResponse(f"""
    <!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Platzi Store App</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }}

        .container {{
            max-width: 600px;
            width: 100%;
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            box-shadow: 0 25px 45px rgba(0, 0, 0, 0.1);
            overflow: hidden;
            animation: fadeInUp 0.8s ease-out;
        }}

        @keyframes fadeInUp {{
            from {{
                opacity: 0;
                transform: translateY(30px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}

        .header {{
            background: linear-gradient(45deg, #667eea, #764ba2);
            color: white;
            padding: 40px 30px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }}

        .header::before {{
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: repeating-linear-gradient(
                45deg,
                transparent,
                transparent 2px,
                rgba(255,255,255,0.1) 2px,
                rgba(255,255,255,0.1) 4px
            );
            animation: slide 20s linear infinite;
        }}

        @keyframes slide {{
            0% {{ transform: translate(-50%, -50%) rotate(0deg); }}
            100% {{ transform: translate(-50%, -50%) rotate(360deg); }}
        }}

        .header-content {{
            position: relative;
            z-index: 1;
        }}

        .header h1 {{
            font-size: 3em;
            margin-bottom: 10px;
            font-weight: 700;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }}

        .header p {{
            font-size: 1.2em;
            opacity: 0.9;
            font-weight: 300;
        }}

        .main-content {{
            padding: 40px 30px;
        }}

        .welcome-text {{
            text-align: center;
            margin-bottom: 40px;
        }}

        .welcome-text h2 {{
            color: #333;
            font-size: 1.8em;
            margin-bottom: 15px;
            font-weight: 600;
        }}

        .status {{
            display: inline-flex;
            align-items: center;
            background: #d4edda;
            color: #155724;
            padding: 12px 20px;
            border-radius: 25px;
            font-weight: 500;
            border: 1px solid #c3e6cb;
            margin-bottom: 30px;
        }}

        .status::before {{
            content: '✅';
            margin-right: 10px;
            font-size: 1.2em;
        }}

        .user-section {{
            background: #f8f9fa;
            margin: 20px 0;
            padding: 25px;
            border-radius: 15px;
            border: 1px solid #e9ecef;
            text-align: center;
        }}

        .user-section.authenticated {{
            background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
            border-color: #c3e6cb;
        }}

        .user-section h3 {{
            color: #495057;
            margin-bottom: 15px;
            font-size: 1.4em;
        }}

        .user-section.authenticated h3 {{
            color: #155724;
        }}

        .user-section p {{
            color: #6c757d;
            margin-bottom: 20px;
            line-height: 1.6;
        }}

        .user-section.authenticated p {{
            color: #155724;
        }}

        .auth-btn {{
            display: inline-block;
            padding: 12px 30px;
            background: linear-gradient(45deg, #667eea, #764ba2);
            color: white;
            text-decoration: none;
            border-radius: 25px;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
            margin: 0 10px;
        }}

        .auth-btn:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
        }}

        .logout-btn {{
            background: linear-gradient(45deg, #dc3545, #c82333);
            box-shadow: 0 4px 15px rgba(220, 53, 69, 0.3);
        }}

        .logout-btn:hover {{
            box-shadow: 0 6px 20px rgba(220, 53, 69, 0.4);
        }}

        .nav-links {{
            display: grid;
            gap: 20px;
            margin-top: 30px;
        }}

        .nav-link {{
            display: flex;
            align-items: center;
            padding: 20px 25px;
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            color: #495057;
            text-decoration: none;
            border-radius: 15px;
            transition: all 0.3s ease;
            border: 1px solid #dee2e6;
            position: relative;
            overflow: hidden;
        }}

        .nav-link::before {{
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.8), transparent);
            transition: left 0.5s;
        }}

        .nav-link:hover::before {{
            left: 100%;
        }}

        .nav-link:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.15);
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }}

        .nav-link .icon {{
            font-size: 2em;
            margin-right: 20px;
            transition: transform 0.3s ease;
        }}

        .nav-link:hover .icon {{
            transform: scale(1.1) rotate(5deg);
        }}

        .nav-link .text {{
            flex: 1;
        }}

        .nav-link .title {{
            font-size: 1.3em;
            font-weight: 600;
            margin-bottom: 5px;
        }}

        .nav-link .description {{
            font-size: 0.9em;
            opacity: 0.8;
        }}

        .nav-link .arrow {{
            font-size: 1.5em;
            transition: transform 0.3s ease;
        }}

        .nav-link:hover .arrow {{
            transform: translateX(5px);
        }}

        .footer {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #6c757d;
            font-size: 0.9em;
            border-top: 1px solid #e9ecef;
        }}

        @media (max-width: 768px) {{
            .container {{
                margin: 10px;
                border-radius: 15px;
            }}

            .header {{
                padding: 30px 20px;
            }}

            .header h1 {{
                font-size: 2.2em;
            }}

            .main-content {{
                padding: 30px 20px;
            }}

            .nav-link {{
                padding: 15px 20px;
            }}

            .nav-link .icon {{
                font-size: 1.5em;
                margin-right: 15px;
            }}

            .nav-link .title {{
                font-size: 1.1em;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="header-content">
                <h1>🛒 Platzi Store</h1>
                <p>Tu tienda online completa</p>
            </div>
        </div>

        <div class="main-content">
            <div class="welcome-text">
                <h2>¡Bienvenido a Platzi Store App!</h2>
                <div class="status">
                    Servidor funcionando correctamente
                </div>
            </div>

            <div class="user-section {'authenticated' if request.user.is_authenticated else ''}">
                {"" if not request.user.is_authenticated else f'''
                <h3>👋 ¡Hola {request.user.first_name or request.user.username}!</h3>
                <p>Tienes acceso completo a todas las funcionalidades de la tienda</p>
                <a href="/accounts/logout/" class="auth-btn logout-btn">Cerrar Sesión</a>
                <a href="/accounts/profile/" class="auth-btn">Mi Perfil</a>
                '''}
                {"" if request.user.is_authenticated else '''
                <h3>🔐 Autenticación</h3>
                <p>Inicia sesión para acceder a todas las funcionalidades</p>
                <a href="/accounts/login/" class="auth-btn">Iniciar Sesión</a>
                <a href="/accounts/register/" class="auth-btn">Registrarse</a>
                '''}
            </div>

            <div class="nav-links">
                <a href="/products/" class="nav-link">
                    <div class="icon">📦</div>
                    <div class="text">
                        <div class="title">Gestión de Productos</div>
                        <div class="description">Ver, crear, editar y eliminar productos</div>
                    </div>
                    <div class="arrow">→</div>
                </a>
                
                {"" if not request.user.is_staff else '''
                <a href="/admin/" class="nav-link">
                    <div class="icon">⚙️</div>
                    <div class="text">
                        <div class="title">Panel de Administración</div>
                        <div class="description">Configuración avanzada del sistema (Solo Staff)</div>
                    </div>
                    <div class="arrow">→</div>
                </a>
                '''}
            </div>
        </div>

        <div class="footer">
            <p>Desarrollado con Django • Platzi Store App © 2024</p>
        </div>
    </div>
</body>
</html>
    """)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('products/', include('products.urls')),
    path('', home_view, name='home'),
    # Establece la vista de login como la página de inicio
]
