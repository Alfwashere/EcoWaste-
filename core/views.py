from django import tasks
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
            role = user.role.strip().lower()
            # ✅ Redirect based on DB role ONLY
            if role == 'worker':
                return redirect('worker_dashboard')
            elif role == 'citizen':
                return redirect('citizen_dashboard')
            elif role == 'admin':
                return redirect('admin_dashboard')

        else:
            return render(request,'core/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request,'core/login.html')

@login_required
def worker_dashboard(request):
    tasks = PickupRequest.objects.filter(status='assigned')
    return render(request, 'core/worker_dashboard.html', {
        'tasks': tasks
    })

from .models import PickupRequest
from django.contrib.auth.decorators import login_required

@login_required
def citizen_dashboard(request):
    if request.method == 'POST':
        waste_type = request.POST.get('waste_type')
        date = request.POST.get('date')
        location = request.POST.get('location')

        PickupRequest.objects.create(
            user=request.user,
            waste_type=waste_type,
            date=date,
            location=location
        )

        return redirect('citizen_dashboard')

    recent_request = PickupRequest.objects.filter(user=request.user).last()

    return render(request, 'core/citizen_dashboard.html', {
        'recent_request': recent_request
    })

@login_required
def admin_dashboard(request):
    workers = User.objects.filter(role='worker')

    total_requests = PickupRequest.objects.all().count()
    completed_pickups = PickupRequest.objects.filter(status='collected').count()
    pending_requests = PickupRequest.objects.filter(status='pending')

    return render(request, 'core/admin_dashboard.html', {
        'workers': workers,
        'requests': pending_requests,
        'active_workers': workers.count(),
        'total_requests': total_requests,
        'completed_pickups': completed_pickups,
    })
from django.contrib import messages

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')

        # 🔍 Check duplicate username
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect('signup')

        # ✅ Create user
        User.objects.create_user(
            username=username,
            password=password,
            role=role
        )

        messages.success(request, "Account created successfully!")
        return redirect('login')

    return render(request, 'core/registe.html')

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

def request_pickup(request):
    if request.method == 'POST':
        messages.success(request, "Pickup request submitted successfully!")
        return redirect('citizen_dashboard')
def assign_request(request, request_id):
    req = PickupRequest.objects.get(id=request_id)
    req.status = 'assigned'
    req.save()
    return redirect('admin_dashboard')

def mark_collected(request, task_id):
    task = PickupRequest.objects.get(id=task_id)
    task.status = 'collected'
    task.save()
    return redirect('worker_dashboard')
    