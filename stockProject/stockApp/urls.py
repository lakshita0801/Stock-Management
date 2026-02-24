from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add-category/', views.add_category, name='add_category'),
    path('add-product/', views.add_product, name='add_product'),
    path('products/', views.product_list, name='product_list'),
    path('stock/', views.stock_transaction, name='stock_transaction'),
    path('delete-product/<int:id>/', views.delete_product, name='delete_product'),
]