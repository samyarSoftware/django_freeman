from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json
from shop.models import Book
from .cart import Cart


def cart_detail(request):
    return render(request, "cart_detail.html")


@require_POST
def add_product(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Book, id=product_id)
    cart.add_product(product)
    return JsonResponse({
        'cart_length': len(cart)
    })


@require_POST
def update_quantity(request):
    data = json.loads(request.body)
    action = data.get('action')
    product_id = data.get('product_id')
    product = get_object_or_404(Book, id=product_id)
    cart = Cart(request)
    if action == 'increase':
        cart.increase(product)
    elif action == 'decrease':
        cart.decrease(product)
    else:
        return JsonResponse({'error': 'unexpected value!'})
    return JsonResponse({
        'cart_length': len(cart),
        'product_count': cart.cart[str(product_id)]['quantity'],
        'total_price': cart.get_total_price(),
        'product_total_price': cart.get_product_total_price(product),
    })


@require_POST
def remove_product(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Book, id=product_id)
    cart.remove(product)

    return JsonResponse({
        'cart_length': len(cart),
        'total_price': cart.get_total_price()
    })