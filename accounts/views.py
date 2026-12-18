from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import LoginForm

# Create your views here.

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is None:
            messages.error(request, f'Entered invalid credentials! try again bitch')
            return redirect('accounts:login')
        login(request, user)
        messages.success(request, f'Welcome {username}')
        return redirect('shop:book_list')
    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect('shop:book_list')