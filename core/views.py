from django.shortcuts import render, redirect
from .models import User
from django.contrib.auth import authenticate
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.decorators import login_required




def index(request):
    return render(request,'core/index.html')
def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)   

            if user.role == 'worker':
                return redirect('worker_dashboard')
            elif user.role == 'citizen':
                return redirect('citizen_dashboard')
            elif user.role == 'admin':
                return redirect('admin_dashboard')
        else:
            return render(request,'core/login.html', {'error': 'Invalid credentials'})

    return render(request,'core/login.html')
@login_required
def worker_dashboard(request):
    return render(request,'core/worker_dashboard.html')

@login_required
def citizen_dashboard(request):
    return render(request,'core/citizen_dashboard.html')

@login_required
def admin_dashboard(request):
    workers = User.objects.filter(role='worker')
    return render(request, 'core/admin_dashboard.html', {
        'workers': workers,
        'active_workers': workers.count()
    })

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role= request.POST.get('role')
        User.objects.create_user(username=username, password=password, role=role)
        return redirect('login')
    return render(request,'core/registe.html')

from django.contrib import messages

def add_worker(request):
    if request.method == 'POST':
        username = request.POST.get('name')
        password = request.POST.get('password')
        role = request.POST.get('role')

        # 🔍 Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('admin_dashboard')

        # ✅ Create user
        User.objects.create_user(
            username=username,
            password=password,
            role=role
        )

        messages.success(request, "Worker added successfully!")
        return redirect('admin_dashboard')
    