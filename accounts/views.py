from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.conf import settings
from .forms import LoginForm, RegisterForm


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('shop:home')
    else:
        form = RegisterForm()
    return render(request, "register.html", {'form': form})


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