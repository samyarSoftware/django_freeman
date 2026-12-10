from json.decoder import JSONArray

from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.http import JsonResponse
from .models import Book, Category


# Create your views here.

def book_list_view(request):
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        books = Book.objects.filter(category__name=request.GET.get('category'))
        return render(request, 'shop/ajax_filtered_book.html', {'books': books})

    books = Book.objects.filter(is_active=True)

    paginator = Paginator(books, 1)
    page_number = request.GET.get('page')
    try:
        books = paginator.get_page(page_number)
    except PageNotAnInteger:
        books = paginator.page(1)
    except EmptyPage:
        books = paginator.page(paginator.num_pages)

    context = {'books': books}
    return render(request, 'shop/book_list.html', context)