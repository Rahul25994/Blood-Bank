from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Donor
from .forms import DonorForm


def home(request):
    return render(request, 'home.html')


@login_required
def donor_create(request):
    if request.method == 'POST':
        form = DonorForm(request.POST, request.FILES)
        if form.is_valid():
            donor = form.save(commit=False)
            donor.user = request.user
            donor.save()
            return redirect('search')
    else:
        form = DonorForm()

    return render(request, 'donors/create.html', {'form': form})


def search(request):
    donors = Donor.objects.filter(available=True)

    blood_group = request.GET.get('blood_group')
    city = request.GET.get('city')

    if blood_group:
        donors = donors.filter(blood_group=blood_group)

    if city:
        donors = donors.filter(city__icontains=city)

    return render(request, 'donors/search.html', {'donors': donors})



@login_required
def donor_list(request):
    donors = Donor.objects.all()
    return render(request, 'donors/donor_list.html', {'donors': donors})
