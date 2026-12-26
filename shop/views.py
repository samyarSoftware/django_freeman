from django.shortcuts import render, get_object_or_404
from django.urls import reverse
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, CreateView
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView
from .models import Book, Category, Comment
from .forms import CommentForm
import json


def home_view(request):
    return render(request, 'shop/home.html')


def book_list_view(request):
    products = Book.actives.all()
    paginator = Paginator(products, 1)
    page_number = request.GET.get('page')
    try:
        products = paginator.get_page(page_number)
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)

    context = {'products': products}
    return render(request, 'shop/book_list.html', context)


class BookDetailView(DetailView):
    model = Book

    def get_object(self, queryset = ...):
        return self.model.actives.get(id=self.kwargs['id'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['book'] = self.object
        context['comments'] = Comment.active.filter(book__id=self.object.id)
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


class CategoryProductListView(ListView):
    template_name = "shop/cat_products.html"
    paginate_by = 1
    context_object_name = 'products'

    def get_queryset(self):
        return Book.actives.select_related('category').filter(category__slug=self.kwargs['category_slug'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = get_object_or_404(Category, slug=self.kwargs['category_slug'])
        return context


class CategoryListView(ListView):
    model = Category
    template_name = 'shop/category_list.html'
    context_object_name = 'categories'


def comment_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        form = CommentForm(data)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.book = get_object_or_404(Book, id=data['book_id'])
            comment.save()
            return render(request, "shop/ajax/new_comment.html", {'comment': comment})

        return JsonResponse({'error': form.errors}, status=400)
    return JsonResponse({'message': 'invalid request method'}, status=405)


class AboutUsView(TemplateView):
    template_name = 'shop/aboutus.html'


class ContactUsView(TemplateView):
    template_name = 'shop/contactus.html'