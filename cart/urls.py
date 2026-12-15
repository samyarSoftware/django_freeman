from django.urls import path
from . import views

app_name = 'cart'

urlpatterns = [
    path('add/<int:product_id>/', views.add_product, name="add_product"),
    path('detail/', views.cart_detail, name="cart_detail"),
    path('update-quantity/', views.update_quantity, name="update_quantity"),
    path('remove/<int:product_id>/', views.remove_product, name="remove_product"),
]