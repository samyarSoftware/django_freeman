from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from accounts.models import User


class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)


class Category(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, blank=True, unique=True, allow_unicode=True)

    def get_absolute_url(self):
        return reverse('shop:category_product_list', kwargs={'category_slug': self.slug})

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name, allow_unicode=True)
        return super().save(*args, **kwargs)


class Book(models.Model):
    name = models.CharField(max_length=255, verbose_name="نام محصول")
    slug = models.SlugField(max_length=255, blank=True, unique=True, allow_unicode=True,
                            verbose_name="اسلاگ (در صورت خالی گذاشتن این فیلد بر اساس نام محصول، نام گذاری می شود)")
    caption = models.CharField(max_length=2500, verbose_name="کپشن")
    description = models.TextField(verbose_name="توضیحات")
    vendor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products', verbose_name="فروشنده")
    writer = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="books", verbose_name="دسته بندی")
    quantity = models.PositiveIntegerField(default=0, verbose_name="موجودیت")
    price = models.PositiveIntegerField(default=0, verbose_name="قیمت")
    discount = models.DecimalField(max_digits=2, decimal_places=0, null=True, blank=True, verbose_name="تخفیف")
    liked_by = models.ManyToManyField(User, related_name='favorites', blank=True, verbose_name="لایک شده توسط")
    is_active = models.BooleanField(default=False, verbose_name="فعال")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="ایجاد شده در")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="بروزرسانی شده در")

    objects = models.Manager()
    actives = ActiveManager()

    @property
    def new_price(self):
        if self.discount:
            return self.price * (100 - self.discount) // 100
        return self.price

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['id', 'slug']),
            models.Index(fields=['name']),
            models.Index(fields=['category'])
        ]
        verbose_name_plural = 'محصولات'

    def __str__(self):
        return f"{self.name}"

    def get_absolute_url(self):
        return reverse('shop:book_detail', kwargs={'id': self.id, 'slug': self.slug})

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name, allow_unicode=True)
        return super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        for img in self.images.all():
            storage, path = img.image_file.storage, img.image_file.path
            storage.delete(path)
        super().delete(*args, **kwargs)


class Image(models.Model):
    product = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="images")
    image_file = models.ImageField(upload_to="book_images/")
    caption = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']
        indexes = [
            models.Index(fields=['-created_at'])
        ]


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="comments")
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    objects = models.Manager()
    active = ActiveManager()

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at'])
        ]

    def __str__(self):
        return f"written by {self.user} for {self.book}"