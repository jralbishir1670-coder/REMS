from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'property', 'amount', 'status', 'timestamp')
    list_filter = ('status', 'timestamp')
    search_fields = ('user__username', 'property__title')
    readonly_fields = ('timestamp',)
