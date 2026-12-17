from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(max_length=500, blank=True)
    business = models.ForeignKey("business.Busine", on_delete=models.CASCADE, related_name="categories")
    is_active = models.BooleanField(default=True)