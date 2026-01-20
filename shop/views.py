from django.shortcuts import render, redirect
from .models import Guitar, Category
from .forms import GuitarForm, RegisterForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth import logout
from django.shortcuts import redirect


@login_required
def guitar_list(request):
    category_id = request.GET.get('category')
    guitars = Guitar.objects.all()

    if category_id:
        guitars = guitars.filter(category_id=category_id)

    categories = Category.objects.all()
    return render(request, 'guitar_list.html', {
        'guitars': guitars,
        'categories': categories
    })

@login_required
def guitar_create(request):
    form = GuitarForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('guitar_list')
    return render(request, 'guitar_form.html', {'form': form})


@login_required
def guitar_update(request, pk):
    guitar = Guitar.objects.get(id=pk)
    form = GuitarForm(request.POST or None, instance=guitar)
    if form.is_valid():
        form.save()
        return redirect('guitar_list')
    return render(request, 'guitar_form.html', {'form': form})


@login_required
def guitar_delete(request, pk):
    guitar = Guitar.objects.get(id=pk)
    if request.method == 'POST':
        guitar.delete()
        return redirect('guitar_list')
    return render(request, 'guitar_confirm_delete.html', {'guitar': guitar})




def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('guitar_list')
    return render(request, 'register.html', {'form': form})

from .models import Guitar, CartItem, Order
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404


@login_required
def add_to_cart(request, guitar_id):
    guitar = get_object_or_404(Guitar, id=guitar_id)
    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        guitar=guitar
    )
    if not created:
        cart_item.quantity += 1
    cart_item.save()
    return redirect('view_cart')


@login_required
def view_cart(request):
    items = CartItem.objects.filter(user=request.user)
    total = sum(item.total_price() for item in items)
    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })


@login_required
def checkout(request):
    items = CartItem.objects.filter(user=request.user)
    if not items:
        return redirect('guitar_list')

    order = Order.objects.create(user=request.user)
    items.delete()  # clear cart after checkout

    return render(request, 'checkout.html', {'order': order})

@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'category_list.html', {'categories': categories})


@login_required
def category_create(request):
    if request.method == 'POST':
        name = request.POST['name']
        Category.objects.create(name=name)
        return redirect('category_list')
    return render(request, 'category_form.html')

def custom_logout(request):
    logout(request)
    return redirect('/')