from django.shortcuts import render, redirect

def home(request):
    """Home page view - redirects to property list"""
    return redirect('property_list')

def about(request):
    """About page view"""
    context = {
        'title': 'About REMS',
    }
    return render(request, 'core/about.html', context)

def contact(request):
    """Contact page view"""
    context = {
        'title': 'Contact Us',
    }
    return render(request, 'core/contact.html', context)
