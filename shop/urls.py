from django.urls import path
from . import views


urlpatterns = [
    path('', views.guitar_list, name='guitar_list'),
    path('add/', views.guitar_create, name='guitar_create'),
    path('edit/<int:pk>/', views.guitar_update, name='guitar_update'),
    path('delete/<int:pk>/', views.guitar_delete, name='guitar_delete'),
    path('add-to-cart/<int:guitar_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('register/', views.register, name='register'),
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_create, name='category_create'),
    path('logout/', views.custom_logout, name='logout'),
]