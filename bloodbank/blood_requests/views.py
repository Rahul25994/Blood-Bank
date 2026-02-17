from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from accounts.decorators import bloodbank_staff_required
from .forms import BloodRequestForm
from .models import BloodRequest


# =========================
# USER: CREATE BLOOD REQUEST
# =========================
@login_required
def create_request(request):
    if request.method == 'POST':
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            # status defaults to Pending
            obj.save()
            return redirect('/')
    else:
        form = BloodRequestForm()

    return render(request, 'blood_requests/create.html', {'form': form})


# =========================
# STAFF / SUPERUSER: VIEW ALL REQUESTS (OPTIONAL)
# =========================
@bloodbank_staff_required
def request_list(request):
    requests = BloodRequest.objects.all().order_by('-created_at')
    return render(
        request,
        'blood_requests/request_list.html',
        {'requests': requests}
    )


# =========================
# STAFF / SUPERUSER: VIEW PENDING REQUESTS
# =========================
@bloodbank_staff_required
def pending_request_list(request):
    requests = BloodRequest.objects.filter(status='Pending').order_by('-created_at')
    return render(
        request,
        'blood_requests/pending_request_list.html',
        {'requests': requests}
    )


# =========================
# STAFF / SUPERUSER ACTIONS
# =========================
@bloodbank_staff_required
def approve_request(request, id):
    req = get_object_or_404(BloodRequest, id=id)
    req.status = 'Approved'
    req.save()
    return redirect('pending-request-list')


@bloodbank_staff_required
def reject_request(request, id):
    req = get_object_or_404(BloodRequest, id=id)
    req.status = 'Rejected'
    req.save()
    return redirect('pending-request-list')


@bloodbank_staff_required
def complete_request(request, id):
    req = get_object_or_404(BloodRequest, id=id)
    req.status = 'Completed'
    req.save()
    return redirect('pending-request-list')
