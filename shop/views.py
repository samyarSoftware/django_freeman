from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.generic.base import TemplateView
from django.views.generic.detail import DetailView
from .models import Book, Category


class HomeView(TemplateView):
    template_name = "shop/home.html"


def book_list_view(request):
    books = Book.actives.select_related('category')

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        books = Book.objects.filter(category__name=request.GET.get('category'))
        return render(request, 'shop/ajax_filtered_book.html', {'books': books})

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


class BookDetailView(DetailView):
    model = Book

    def get_object(self, queryset = ...):
        return self.model.actives.get(id=self.kwargs['id'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['book'] = self.object
        return context


@login_required
def like_action_view(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if book.liked_by.filter(id=request.user.id).exists():
        book.liked_by.remove(request.user.id)
        liked = False
    else:
        book.liked_by.add(request.user.id)
        liked = True

    return JsonResponse({'liked': liked})