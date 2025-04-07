from collections import defaultdict

from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, get_object_or_404

from location.models import Region, SubRegion
from .forms import BloodRequestForm, DonorRegistrationForm
from .models import ClinicBlood, DonorRegistration, BloodRequest


def blood_search(request):
    bloods = ClinicBlood.objects.all()

    # Number of blood types available and their quantity in all clinics.
    blood_type_count = defaultdict(int)
    for blood in bloods:
        blood_type_count[blood.blood_type] += blood.quantity
    blood_type_count = dict(blood_type_count)

    # Get query parameters for search and filtering.
    search_query = request.GET.get('search', '')
    clinic_filter = request.GET.get('clinic', '')
    blood_type_filter = request.GET.get('blood_type', '')
    region_filter = request.GET.get('region', '')
    subregion_filter = request.GET.get('subregion', '')

    # Apply filters if search query or filters are provided
    if search_query:
        bloods = bloods.filter(Q(clinic__name__icontains=search_query) | Q(blood_type__icontains=search_query))

    if clinic_filter:
        bloods = bloods.filter(clinic__name__icontains=clinic_filter)

    if blood_type_filter:
        bloods = bloods.filter(blood_type=blood_type_filter)

    if region_filter:
        bloods = bloods.filter(clinic__subregion__region__name=region_filter)

    if subregion_filter:
        bloods = bloods.filter(clinic__subregion__name=subregion_filter)

    sort_by = request.GET.get('sort_by', 'clinic__name')
    bloods = bloods.order_by(sort_by)
    clinics = ClinicBlood.objects.values('clinic__name').distinct()
    blood_types = ClinicBlood.objects.values('blood_type').distinct()
    regions = Region.objects.all()
    subregions = SubRegion.objects.all()

    return render(request, 'blood/blood_search.html', {
        'bloods': bloods,
        'search_query': search_query,
        'clinic_filter': clinic_filter,
        'blood_type_filter': blood_type_filter,
        'region_filter': region_filter,
        'subregion_filter': subregion_filter,
        'clinics': clinics,
        'blood_types': blood_types,
        'regions': regions,
        'subregions': subregions,
        "blood_type_count": blood_type_count,
    })


@login_required(login_url='/login/')
def blood_request(request):
    if request.method == 'POST':
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            blood_request = form.save(commit=False)
            blood_request.user = request.user
            blood_request.save()
            context = {
                'status': 'submitted',
                'message': "Your blood request was submitted successfully. We'll review it soon!",
                'alert_type': 'success',  # could be: success, info, warning, danger
                'action_url': 'profile',
                'action': 'Check my pending requests',
            }
            return render(request, 'shared/status.html', context)
    else:
        form = BloodRequestForm()
    return render(request, 'blood/blood_request.html', {'form': form})


def eligibility_check(request):
    return render(request, 'blood/eligibility_form.html')


def donor_registration(request):
    return render(request, 'blood/donor_registration.html')


@login_required(login_url='/login/')
def donor_registration_form(request):
    # Check if user already has a pending donor registration
    existing_request = DonorRegistration.objects.filter(user=request.user, status='Pending').first()

    if existing_request:
        context = {
            'status': 'pending',
            'message': "You have already submitted a donor registration request. Please wait for approval.",
            'alert_type': 'warning',
            'action_url': 'profile',
            'action': 'Check my pending requests',
        }
        return render(request, 'shared/status.html', context)

    if request.method == 'POST':
        form = DonorRegistrationForm(request.POST)
        if form.is_valid():
            donor_registration = form.save(commit=False)
            donor_registration.user = request.user
            donor_registration.status = 'Pending'
            donor_registration.save()
            context = {
                'status': 'submitted',
                'message': "Your donor registration was submitted successfully. We'll review it soon!",
                'alert_type': 'success',
                'action_url': 'profile',
                'action': 'Check my pending requests',
            }
            return render(request, 'shared/status.html', context)
    else:
        form = DonorRegistrationForm()

    return render(request, 'blood/donor_registration_form.html', {'form': form})


@login_required(login_url='/login/')
def donation_appointment_details_view(request, request_id):
    donor_registration = get_object_or_404(DonorRegistration, id=request_id, status='Approved')
    return render(request, 'blood/donation_appointment_details.html', {'donor_registration': donor_registration})


@login_required(login_url='/login/')
def blood_pickup_details_view(request, request_id):
    blood_request = get_object_or_404(BloodRequest, id=request_id, status='Approved')
    return render(request, 'blood/blood_pickup_details.html', {'blood_request': blood_request})
