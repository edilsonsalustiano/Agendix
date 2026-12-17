from django.db import models
from django.conf import settings


class Busine(models.Model):
    name = models.CharField(max_length=200)
    cnpj = models.CharField(max_length=14)
    phone = models.CharField(max_length=11)
    email = models.EmailField(max_length=254, unique=True)
    address = models.CharField(max_length=200)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='business')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name