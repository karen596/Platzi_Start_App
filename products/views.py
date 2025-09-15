from django.shortcuts import render, redirect
from django.contrib import messages
import requests
from django.conf import settings
from django.contrib.auth.decorators import login_required # Asegúrate de importar esto

@login_required # Añade esta línea
def product_list(request):
    """Vista para listar todos los productos"""
    # ... el resto de tu código para obtener los productos

def product_list(request):
    """Vista para listar todos los productos"""
    try:
        # Obtener productos de la API externa de Platzi
        response = requests.get(f"{settings.PLATZI_API_BASE_URL}products")
        if response.status_code == 200:
            products = response.json()
            # Limitar a los primeros 20 productos para mejor rendimiento
            products = products[:20]
        else:
            products = []
            messages.error(request, "No se pudieron cargar los productos")
    except Exception as e:
        products = []
        messages.error(request, f"Error al conectar con la API: {str(e)}")
    
    context = {
        'products': products,
        'title': 'Lista de Productos'
    }
    return render(request, 'products/product_list.html', context)

def product_create(request):
    """Vista para crear un nuevo producto"""
    if request.method == 'POST':
        try:
            # Datos del formulario
            data = {
                'title': request.POST.get('title'),
                'price': float(request.POST.get('price', 0)),
                'description': request.POST.get('description'),
                'categoryId': int(request.POST.get('categoryId', 1)),
                'images': [request.POST.get('image_url', 'https://via.placeholder.com/300')]
            }
            
            # Enviar a la API de Platzi
            response = requests.post(
                f"{settings.PLATZI_API_BASE_URL}products",
                json=data
            )
            
            if response.status_code in [200, 201]:
                messages.success(request, 'Producto creado exitosamente')
                return redirect('products:product_list')
            else:
                messages.error(request, 'Error al crear el producto')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    
    # Obtener categorías para el formulario
    try:
        categories_response = requests.get(f"{settings.PLATZI_API_BASE_URL}categories")
        categories = categories_response.json() if categories_response.status_code == 200 else []
    except:
        categories = []
    
    context = {
        'categories': categories,
        'title': 'Crear Producto'
    }
    return render(request, 'products/product_form.html', context)

def product_update(request, product_id):
    """Vista para actualizar un producto existente"""
    try:
        # Obtener el producto actual
        response = requests.get(f"{settings.PLATZI_API_BASE_URL}products/{product_id}")
        if response.status_code != 200:
            messages.error(request, 'Producto no encontrado')
            return redirect('products:product_list')
        
        product = response.json()
        
        if request.method == 'POST':
            # Datos del formulario para actualizar
            data = {
                'title': request.POST.get('title'),
                'price': float(request.POST.get('price', 0)),
                'description': request.POST.get('description'),
                'categoryId': int(request.POST.get('categoryId', 1)),
                'images': [request.POST.get('image_url', product.get('images', [''])[0])]
            }
            
            # Enviar actualización a la API
            update_response = requests.put(
                f"{settings.PLATZI_API_BASE_URL}products/{product_id}",
                json=data
            )
            
            if update_response.status_code == 200:
                messages.success(request, 'Producto actualizado exitosamente')
                return redirect('products:product_list')
            else:
                messages.error(request, 'Error al actualizar el producto')
        
        # Obtener categorías para el formulario
        categories_response = requests.get(f"{settings.PLATZI_API_BASE_URL}categories")
        categories = categories_response.json() if categories_response.status_code == 200 else []
        
        context = {
            'product': product,
            'categories': categories,
            'title': 'Editar Producto',
            'is_edit': True
        }
        return render(request, 'products/product_form.html', context)
        
    except Exception as e:
        messages.error(request, f'Error: {str(e)}')
        return redirect('products:product_list')

def product_delete(request, product_id):
    """Vista para eliminar un producto"""
    try:
        response = requests.delete(f"{settings.PLATZI_API_BASE_URL}products/{product_id}")
        
        if response.status_code == 200:
            messages.success(request, 'Producto eliminado exitosamente')
        else:
            messages.error(request, 'Error al eliminar el producto')
            
    except Exception as e:
        messages.error(request, f'Error: {str(e)}')
    
    return redirect('products:product_list')