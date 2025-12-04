from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from transactions.models import Transaction
from .forms import UserRegistrationForm

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful. You can now log in.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'users/register.html', {'form': form})

@login_required
def client_dashboard(request):
    if request.user.role != 'CLIENT':
        return redirect('home')
        
    transactions = Transaction.objects.filter(user=request.user).order_by('-timestamp')[:5]
    
    context = {
        'recent_transactions': transactions,
    }
    return render(request, 'users/client_dashboard.html', context)
