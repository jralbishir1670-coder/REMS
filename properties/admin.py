from django.contrib import admin
from .models import Property

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'location', 'property_type', 'status', 'agent', 'created_at')
    list_filter = ('property_type', 'status', 'created_at')
    search_fields = ('title', 'location', 'description')
    raw_id_fields = ('agent',)
