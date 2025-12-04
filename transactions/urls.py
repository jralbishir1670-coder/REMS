from django.urls import path
from . import views

app_name = 'transactions'

urlpatterns = [
    path('create/<int:property_id>/', views.create_transaction, name='create_transaction'),
    path('<int:pk>/', views.transaction_detail, name='transaction_detail'),
    path('history/', views.transaction_history, name='transaction_history'),
]
