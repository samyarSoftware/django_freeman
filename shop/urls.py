from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.home_view, name="home"),
    path('books/', views.book_list_view, name='book_list'),
    path('book/<int:id>/<str:slug>/', views.BookDetailView.as_view(), name='book_detail'),
    path('like-action/<int:book_id>/', views.like_action_view, name='like_action'),
    path('categories/', views.CategoryListView.as_view(), name="category_list"),
    path('categories/<str:category_slug>/', views.CategoryProductListView.as_view(), name='category_product_list'),
    # path('add-comment/<int:book_id>/<str:book_slug>/', views.CommentCreateView.as_view(), name='add_comment'),
    path('comment/', views.comment_view, name="comment"),
    path('aboutus/', views.AboutUsView.as_view(), name='aboutus'),
    path('contactus/', views.ContactUsView.as_view(), name='contactus'),
]