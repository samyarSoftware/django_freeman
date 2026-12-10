from .models import Category


def categories_func(request):
    return {'categories': Category.objects.all()}