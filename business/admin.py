from django.contrib import admin
from .models import Busine



class BusineAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'owner', 'is_active', 'created_at',)
    list_filter = ('is_active',)
    search_fields = ('name',)

admin.site.register(Busine, BusineAdmin)