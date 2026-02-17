from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm
from donors.models import Donor
from blood_requests.models import BloodRequest


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(
                request,
                'accounts/login.html',
                {'error': 'Invalid Credentials'}
            )

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):

    # STAFF / ADMIN DASHBOARD
    if request.user.is_superuser or (
        hasattr(request.user, 'profile') and request.user.profile.role == 'STAFF'
    ):
        context = {
            'role': 'STAFF',
            'total_donors': Donor.objects.count(),
            'pending_requests': BloodRequest.objects.filter(status='Pending').count(),
            'approved_requests': BloodRequest.objects.filter(status='Approved').count(),
            'completed_requests': BloodRequest.objects.filter(status='Completed').count(),
        }

    # NORMAL USER DASHBOARD
    else:
        user_requests = BloodRequest.objects.filter(
            user=request.user
        ).order_by('-created_at')

        context = {
            'role': 'USER',
            'user_requests': user_requests,
        }

    return render(request, 'accounts/dashboard.html', context)
