from configapp.forms import CategoryForm, ProductForm, SuppliersForm, Order_detailsForm, OrdersForm  # TO'G'RILANDI
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Category, Product, Suppliers, Order_details, Orders

def index(request):
    cat = Category.objects.all()
    pro = Product.objects.all()
    content = {
        "cat": cat,
        "pro": pro,
    }
    return render(request, 'index.html', content)

def category(request, pk):
    pro = Product.objects.filter(category=pk)
    category = Category.objects.all()
    content = {
        "pro": pro,
        "category": category
    }
    return render(request, 'category.html', content)

def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            Category.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = CategoryForm()
    return render(request, 'add_category.html', {'form': form})

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            Product.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = ProductForm()
    return render(request, "add_product.html", {"form": form})

def add_suppliers(request):
    if request.method == 'POST':
        form = SuppliersForm(request.POST)
        if form.is_valid():
            Suppliers.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = SuppliersForm()
    return render(request, "add_suppliers.html", {"form": form})

def add_order_details(request):
    if request.method == 'POST':
        form = Order_detailsForm(request.POST)
        if form.is_valid():
            Order_details.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = Order_detailsForm()
    return render(request, "add_order_details.html", {"form": form})

def add_orders(request):
    if request.method == 'POST':
        form = OrdersForm(request.POST)
        if form.is_valid():
            Orders.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = OrdersForm()
    return render(request, "add_orders.html", {"form": form})





def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category_name = category.category_name
        category.delete()
        messages.success(request, f'"{category_name}" kategoriyasi o\'chirildi!')
        return redirect('home')

    # GET so'rovida tasdiq sahifasiga yo'naltiramiz
    return render(request, 'delete_confirm.html', {
        'object': category,
        'object_type': 'kategoriya',
        'delete_url': 'delete_category'
    })


def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product_name = product.product_name
        product.delete()
        messages.success(request, f'"{product_name}" mahsuloti o\'chirildi!')
        return redirect('home')

    return render(request, 'delete_confirm.html', {
        'object': product,
        'object_type': 'mahsulot',
        'delete_url': 'delete_product'
    })


def delete_supplier(request, pk):
    supplier = get_object_or_404(Suppliers, pk=pk)
    if request.method == 'POST':
        supplier_name = supplier.company_name
        supplier.delete()
        messages.success(request, f'"{supplier_name}" yetkazib beruvchi o\'chirildi!')
        return redirect('home')

    return render(request, 'delete_confirm.html', {
        'object': supplier,
        'object_type': 'yetkazib beruvchi',
        'delete_url': 'delete_supplier'
    })


def delete_order_detail(request, pk):
    order_detail = get_object_or_404(Order_details, pk=pk)
    if request.method == 'POST':
        order_detail.delete()
        messages.success(request, 'Buyurtma tafsiloti o\'chirildi!')
        return redirect('home')

    return render(request, 'delete_confirm.html', {
        'object': order_detail,
        'object_type': 'buyurtma tafsiloti',
        'delete_url': 'delete_order_detail'
    })


def delete_order(request, pk):
    order = get_object_or_404(Orders, pk=pk)
    if request.method == 'POST':
        order.delete()
        messages.success(request, 'Buyurtma o\'chirildi!')
        return redirect('home')

    return render(request, 'delete_confirm.html', {
        'object': order,
        'object_type': 'buyurtma',
        'delete_url': 'delete_order'
    })