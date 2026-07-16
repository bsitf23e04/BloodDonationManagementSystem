from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (
    BloodRequestForm,
    BloodStockForm,
    DonationHistoryForm,
    DonorProfileForm,
    DonorRegistrationForm,
    PatientProfileForm,
    PatientRegistrationForm,
)
from .models import BloodRequest, BloodStock, DonationHistory, Donor, Notification, Patient


def home(request):
    context = {
        'total_donors': Donor.objects.count(),
        'available_donors': Donor.objects.filter(is_available=True).count(),
        'pending_requests': BloodRequest.objects.filter(status='Pending').count(),
        'blood_units': BloodStock.objects.aggregate(total=Sum('units_available'))['total'] or 0,
        'notifications': Notification.objects.filter(is_active=True)[:4],
    }
    return render(request, 'core/home.html', context)


def signup(request):
    return render(request, 'core/signup.html')


@login_required
def dashboard(request):
    context = {
        'total_donors': Donor.objects.count(),
        'total_requests': BloodRequest.objects.count(),
        'pending_requests': BloodRequest.objects.filter(status='Pending').count(),
        'blood_units': BloodStock.objects.aggregate(total=Sum('units_available'))['total'] or 0,
        'stocks': BloodStock.objects.all(),
        'recent_requests': BloodRequest.objects.select_related('patient')[:6],
        'requests_by_group': BloodRequest.objects.values('required_blood_group').annotate(total=Count('id')),
    }
    return render(request, 'core/dashboard.html', context)


def donor_register(request):
    if request.method == 'POST':
        user_form = DonorRegistrationForm(request.POST)
        profile_form = DonorProfileForm(request.POST)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            user.email = user_form.cleaned_data['email']
            user.save()
            donor = profile_form.save(commit=False)
            donor.user = user
            donor.save()
            login(request, user)
            messages.success(request, 'Donor account created successfully.')
            return redirect('dashboard')
    else:
        user_form = DonorRegistrationForm()
        profile_form = DonorProfileForm()
    return render(request, 'core/register.html', {'user_form': user_form, 'profile_form': profile_form, 'role': 'Donor'})


def patient_register(request):
    if request.method == 'POST':
        user_form = PatientRegistrationForm(request.POST)
        profile_form = PatientProfileForm(request.POST)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            user.email = user_form.cleaned_data['email']
            user.save()
            patient = profile_form.save(commit=False)
            patient.user = user
            patient.save()
            login(request, user)
            messages.success(request, 'Patient account created successfully.')
            return redirect('request_blood')
    else:
        user_form = PatientRegistrationForm()
        profile_form = PatientProfileForm()
    return render(request, 'core/register.html', {'user_form': user_form, 'profile_form': profile_form, 'role': 'Patient'})


@login_required
def donor_profile(request):
    donor = get_object_or_404(Donor, user=request.user)
    if request.method == 'POST':
        form = DonorProfileForm(request.POST, instance=donor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('donor_profile')
    else:
        form = DonorProfileForm(instance=donor)
    return render(request, 'core/donor_profile.html', {'form': form, 'donor': donor})


@login_required
def donor_history(request):
    donor = get_object_or_404(Donor, user=request.user)
    donations = donor.donations.select_related('hospital')
    return render(request, 'core/donor_history.html', {'donor': donor, 'donations': donations})


def donor_search(request):
    donors = Donor.objects.all()
    blood_group = request.GET.get('blood_group', '')
    city = request.GET.get('city', '')
    available = request.GET.get('available', '')

    if blood_group:
        donors = donors.filter(blood_group=blood_group)
    if city:
        donors = donors.filter(city__icontains=city)
    if available == 'on':
        donors = donors.filter(is_available=True)

    return render(request, 'core/donor_search.html', {
        'donors': donors,
        'blood_group': blood_group,
        'city': city,
        'available': available,
    })


@login_required
def request_blood(request):
    patient = get_object_or_404(Patient, user=request.user)
    if request.method == 'POST':
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            blood_request = form.save(commit=False)
            blood_request.patient = patient
            blood_request.save()
            messages.success(request, 'Blood request submitted.')
            return redirect('my_requests')
    else:
        form = BloodRequestForm(initial={'city': patient.city})
    return render(request, 'core/request_blood.html', {'form': form})


@login_required
def my_requests(request):
    patient = get_object_or_404(Patient, user=request.user)
    requests = patient.blood_requests.select_related('hospital')
    return render(request, 'core/my_requests.html', {'requests': requests})


@staff_member_required
def manage_stock(request):
    if request.method == 'POST':
        form = BloodStockForm(request.POST)
        if form.is_valid():
            stock, _ = BloodStock.objects.update_or_create(
                blood_group=form.cleaned_data['blood_group'],
                defaults={'units_available': form.cleaned_data['units_available']},
            )
            messages.success(request, f'{stock.blood_group} stock updated.')
            return redirect('manage_stock')
    else:
        form = BloodStockForm()
    return render(request, 'core/manage_stock.html', {'form': form, 'stocks': BloodStock.objects.all()})


@staff_member_required
def manage_requests(request):
    requests = BloodRequest.objects.select_related('patient', 'hospital')
    return render(request, 'core/manage_requests.html', {'requests': requests})


@staff_member_required
def update_request_status(request, pk, status):
    blood_request = get_object_or_404(BloodRequest, pk=pk)
    allowed = {'Approved', 'Rejected', 'Fulfilled'}
    if status in allowed:
        blood_request.status = status
        blood_request.save()
        messages.success(request, f'Request marked as {status}.')
    return redirect('manage_requests')


@staff_member_required
def record_donation(request):
    if request.method == 'POST':
        form = DonationHistoryForm(request.POST)
        if form.is_valid():
            donation = form.save()
            donation.donor.last_donation_date = donation.donation_date
            donation.donor.save(update_fields=['last_donation_date'])
            stock, _ = BloodStock.objects.get_or_create(blood_group=donation.blood_group)
            stock.units_available += donation.quantity
            stock.save()
            messages.success(request, 'Donation recorded and stock updated.')
            return redirect('record_donation')
    else:
        form = DonationHistoryForm()
    donations = DonationHistory.objects.select_related('donor', 'hospital')[:10]
    return render(request, 'core/record_donation.html', {'form': form, 'donations': donations})

# Create your views here.
