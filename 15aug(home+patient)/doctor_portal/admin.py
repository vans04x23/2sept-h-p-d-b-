from django.contrib import admin
from .models import Doctor

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'qualification', 'specialty')
    search_fields = ('name', 'user__username', 'specialty__name')

# Register your models here.
