from django.contrib import admin
from .models import Guitar, Category, Order, CartItem

admin.site.register(Guitar)
admin.site.register(Category)
admin.site.register(CartItem)
admin.site.register(Order)
