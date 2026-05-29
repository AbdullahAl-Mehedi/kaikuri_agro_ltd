from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('after_login')

    else:
        form = SignUpForm()

    return render(request, 'accounts/signup.html', {'form': form})


def login_view(request):
    error = None

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('after_login')
        else:
            error = "Invalid email/username or password."

    return render(request, 'accounts/login.html', {'error': error})


@login_required
def after_login(request):
    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard')
    else:
        return redirect('customer_dashboard')


@login_required
def customer_dashboard(request):
    return render(request, 'accounts/customer_dashboard.html')


@login_required
def admin_dashboard(request):
    return render(request, 'accounts/admin_dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('home')