from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from shop.models import Book
from .cart import Cart


@require_POST
def add_product(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Book, id=product_id)
    cart.add_product(product)
    return JsonResponse({
        'cart_length': len(cart)
    })