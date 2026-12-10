from django import template
from django.shortcuts import get_object_or_404
from ..models import Category

register = template.Library()

@register.simple_tag()
def books_count(category):
    category_obj = get_object_or_404(Category, name=category)
    return category_obj.books.count()