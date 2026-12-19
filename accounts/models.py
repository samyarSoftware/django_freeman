from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator


class User(AbstractUser):
    username = None
    first_name = models.CharField(max_length=200, null=True, blank=True)
    last_name = models.CharField(max_length=200, null=True, blank=True)
    phone = models.CharField(max_length=12, unique=True, null=True, validators=[RegexValidator(
                                     regex=r'^(09\d{9})',
                                     message='شماره تلفن معتبر نیست.',
                                     code='invalid_phone',
                                 )
                             ])
    email = models.EmailField(max_length=200, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS:list = []

    def __str__(self):
        return self.phone