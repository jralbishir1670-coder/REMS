from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Property
from .forms import PropertyForm

def property_list(request):
    properties = Property.objects.filter(status='AVAILABLE')
    
    # Filtering
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    location = request.GET.get('location')
    property_type = request.GET.get('type')

    if min_price:
        properties = properties.filter(price__gte=min_price)
    if max_price:
        properties = properties.filter(price__lte=max_price)
    if location:
        properties = properties.filter(location__icontains=location)
    if property_type:
        properties = properties.filter(property_type=property_type)

    context = {
        'properties': properties,
        'locations': Property.objects.values_list('location', flat=True).distinct(),
    }
    return render(request, 'properties/property_list.html', context)

def property_detail(request, pk):
    property_obj = get_object_or_404(Property, pk=pk)
    return render(request, 'properties/property_detail.html', {'property': property_obj})

# Agent Dashboard Views
@login_required
def agent_dashboard(request):
    if request.user.role != 'AGENT':
        messages.error(request, 'Access denied. Agent role required.')
        return redirect('properties:property_list')
    
    properties = Property.objects.filter(agent=request.user)
    context = {
        'properties': properties,
        'total_properties': properties.count(),
        'available_properties': properties.filter(status='AVAILABLE').count(),
        'sold_properties': properties.filter(status='SOLD').count(),
        'rented_properties': properties.filter(status='RENTED').count(),
    }
    return render(request, 'properties/agent_dashboard.html', context)

@login_required
def property_create(request):
    if request.user.role != 'AGENT':
        messages.error(request, 'Access denied. Agent role required.')
        return redirect('properties:property_list')
    
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            property_obj = form.save(commit=False)
            property_obj.agent = request.user
            property_obj.save()
            messages.success(request, 'Property created successfully!')
            return redirect('properties:agent_dashboard')
    else:
        form = PropertyForm()
    
    return render(request, 'properties/property_form.html', {'form': form, 'action': 'Create'})

@login_required
def property_edit(request, pk):
    property_obj = get_object_or_404(Property, pk=pk)
    
    if property_obj.agent != request.user and request.user.role != 'ADMIN':
        messages.error(request, 'You do not have permission to edit this property.')
        return redirect('properties:property_list')
    
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=property_obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Property updated successfully!')
            return redirect('properties:agent_dashboard')
    else:
        form = PropertyForm(instance=property_obj)
    
    return render(request, 'properties/property_form.html', {'form': form, 'action': 'Edit', 'property': property_obj})

@login_required
def property_delete(request, pk):
    property_obj = get_object_or_404(Property, pk=pk)
    
    if property_obj.agent != request.user and request.user.role != 'ADMIN':
        messages.error(request, 'You do not have permission to delete this property.')
        return redirect('properties:property_list')
    
    if request.method == 'POST':
        property_obj.delete()
        messages.success(request, 'Property deleted successfully!')
        return redirect('properties:agent_dashboard')
    
    return render(request, 'properties/property_confirm_delete.html', {'property': property_obj})
