from django.shortcuts import render, redirect
from .models import Category, Product, StockTransaction
from .forms import CategoryForm, ProductForm, StockTransactionForm
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    products = Product.objects.all()
    total_products = products.count()
    total_stock = sum(p.quantity for p in products)
    low_stock_count = 0
    for product in products:
        if product.quantity < product.reorder_level:
            low_stock_count += 1

    context = {
        'total_products': total_products,
        'total_stock': total_stock,
        'low_stock_count': low_stock_count,
    }
    return render(request, 'dashboard.html', context)

@login_required
def add_category(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'add_category.html', {'form': form})

@login_required
def add_product(request):
    form = ProductForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'add_product.html', {'form': form})

@login_required
def product_list(request):
    products = Product.objects.all()

    query = request.GET.get('q')
    if query:
        products = products.filter(name__icontains=query)

    return render(request, 'product_list.html', {'products': products})

@login_required
def stock_transaction(request):
    if request.method == "POST":
        form = StockTransactionForm(request.POST)
        if form.is_valid():
            stock = form.save()

            product = Product.objects.get(id=stock.product.id)

            if stock.transaction_type == "stock_in":
                product.quantity += stock.quantity
            else: 
                product.quantity -= stock.quantity
                if product.quantity < 0:
                    product.quantity = 0

            product.save()

            return redirect("product_list")
    else:
        form = StockTransactionForm()

    return render(request, "stock_transaction.html", {"form": form})

@login_required
def delete_product(request, id):
    product = Product.objects.get(id=id)

    if not request.user.is_superuser:
        return redirect('product_list')

    product.delete()
    return redirect('product_list')