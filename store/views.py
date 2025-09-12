import requests
from django.shortcuts import render, redirect
from django import forms

BASE_URL = "https://api.escuelajs.co/api/v1/products/"

# Formulario simple
class ProductForm(forms.Form):
    title = forms.CharField(max_length=100, label="Nombre del producto")
    price = forms.FloatField(label="Precio")
    description = forms.CharField(widget=forms.Textarea, label="Descripción")
    categoryId = forms.IntegerField(label="ID Categoría (1-5)")
    urls = forms.CharField(widget=forms.Textarea,label="Url de la imagen del producto", required=False)
    

def home(request):
    return render(request, "store/home.html")

def product_list(request):
    response = requests.get(BASE_URL)
    products = response.json()

    # Clasificar por categoría
    categories = {}
    for product in products:
        category = product["category"]["name"]
        if category not in categories:
            categories[category] = []
        categories[category].append(product)

    return render(request, "store/product_list.html", {"categories": categories})


def product_detail(request, pk):
    response = requests.get(f"{BASE_URL}{pk}")
    product = response.json()
    return render(request, "store/product_detail.html", {"product": product})

def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            image_urls = [url.strip() for url in data["urls"].split(",")] if data["urls"] else ["https://placeimg.com/640/480/any"]

            new_product = {
                "title": data["title"],
                "price": data["price"],
                "description": data["description"],
                "categoryId": data["categoryId"],
                "images": image_urls
            }
            requests.post(BASE_URL, json=new_product)
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "store/product_form.html", {"form": form})


def product_update(request, pk):
    response = requests.get(f"{BASE_URL}{pk}")
    product = response.json()
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            image_urls = [url.strip() for url in data["urls"].split(",")] if data["urls"] else product.get("images", ["https://placeimg.com/640/480/any"])

            updated_product = {
                "title": data["title"],
                "price": data["price"],
                "description": data["description"],
                "images": image_urls
            }
            requests.put(f"{BASE_URL}{pk}", json=updated_product)
            return redirect("product_detail", pk=pk)
    else:
        form = ProductForm(initial={
            "title": product["title"],
            "price": product["price"],
            "description": product["description"],
            "categoryId": product["category"]["id"],
            "urls": ", ".join(product.get("images", []))
        })
    return render(request, "store/product_form.html", {"form": form})


def product_delete(request, pk):
    if request.method == "POST":
        requests.delete(f"{BASE_URL}{pk}")
        return redirect("product_list")
    return render(request, "store/product_delete.html", {"pk": pk})

