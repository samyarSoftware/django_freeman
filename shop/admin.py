from django.contrib import admin
from .models import *

# Register your models here.

class ImageInline(admin.StackedInline):
    model = Image
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')


@admin.register(Book)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['vendor', 'name', 'new_price', 'quantity']
    inlines = [ImageInline,]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'book']