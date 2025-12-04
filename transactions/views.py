from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from properties.models import Property
from .models import Transaction
from .forms import TransactionForm

@login_required
def create_transaction(request, property_id):
    property_obj = get_object_or_404(Property, pk=property_id)
    
    # Check if property is available
    if property_obj.status != 'AVAILABLE':
        messages.error(request, 'This property is no longer available.')
        return redirect('properties:property_detail', pk=property_id)
    
    if request.method == 'POST':
        # Create transaction
        transaction = Transaction.objects.create(
            user=request.user,
            property=property_obj,
            amount=property_obj.price,
            status='PENDING'
        )
        
        # Simulate payment processing
        # In production, integrate with Stripe or another payment gateway
        transaction.status = 'COMPLETED'
        transaction.save()
        
        # Update property status
        if property_obj.property_type == 'SALE':
            property_obj.status = 'SOLD'
        else:
            property_obj.status = 'RENTED'
        property_obj.save()
        
        messages.success(request, 'Transaction completed successfully!')
        return redirect('transactions:transaction_detail', pk=transaction.pk)
    
    context = {
        'property': property_obj,
    }
    return render(request, 'transactions/create_transaction.html', context)

@login_required
def transaction_detail(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    
    # Ensure user can only view their own transactions or is admin
    if transaction.user != request.user and request.user.role != 'ADMIN':
        messages.error(request, 'Access denied.')
        return redirect('properties:property_list')
    
    return render(request, 'transactions/transaction_detail.html', {'transaction': transaction})

@login_required
def transaction_history(request):
    transactions = Transaction.objects.filter(user=request.user).order_by('-timestamp')
    
    context = {
        'transactions': transactions,
        'total_transactions': transactions.count(),
        'completed_transactions': transactions.filter(status='COMPLETED').count(),
        'pending_transactions': transactions.filter(status='PENDING').count(),
    }
    return render(request, 'transactions/transaction_history.html', context)
