from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse

def home(request):
    """Home page view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'employees/home.html', {'title': 'Placement Portal'})

@login_required
def dashboard(request):
    """Dashboard view for authenticated users"""
    return render(request, 'employees/dashboard.html', {'title': 'Dashboard'})

def sign_in(request):
    """Sign in view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'employees/sign_in.html', {'title': 'Sign In'})

def sign_out(request):
    """Sign out view"""
    logout(request)
    return redirect('home')
