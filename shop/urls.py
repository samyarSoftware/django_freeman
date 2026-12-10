from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('books/', views.book_list_view, name='book_list'),
]