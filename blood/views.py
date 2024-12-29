from django.shortcuts import render
from .models import ClinicBlood
from location.models import Region, SubRegion
from django.db.models import Q


def blood_list(request):
    # Get query parameters for search and filtering
    search_query = request.GET.get('search', '')
    clinic_filter = request.GET.get('clinic', '')
    blood_type_filter = request.GET.get('blood_type', '')
    region_filter = request.GET.get('region', '')
    subregion_filter = request.GET.get('subregion', '')

    # Start with all ClinicBlood records
    bloods = ClinicBlood.objects.all()

    # Apply filters if search query or filters are provided
    if search_query:
        bloods = bloods.filter(Q(clinic__name__icontains=search_query) | Q(blood_type__icontains=search_query))

    if clinic_filter:
        bloods = bloods.filter(clinic__name__icontains=clinic_filter)

    if blood_type_filter:
        bloods = bloods.filter(blood_type=blood_type_filter)

    if region_filter:
        bloods = bloods.filter(clinic__region__name=region_filter)

    if subregion_filter:
        bloods = bloods.filter(clinic__subregion__name=subregion_filter)

    # You can add sorting logic (e.g., sorting by clinic name or blood type)
    sort_by = request.GET.get('sort_by', 'clinic__name')
    bloods = bloods.order_by(sort_by)

    # Get available clinics, blood types, regions, and subregions for the filter options
    clinics = ClinicBlood.objects.values('clinic__name').distinct()
    blood_types = ClinicBlood.objects.values('blood_type').distinct()
    regions = Region.objects.all()
    subregions = SubRegion.objects.all()

    return render(request, 'blood/blood_list.html', {
        'bloods': bloods,
        'search_query': search_query,
        'clinic_filter': clinic_filter,
        'blood_type_filter': blood_type_filter,
        'region_filter': region_filter,
        'subregion_filter': subregion_filter,
        'clinics': clinics,
        'blood_types': blood_types,
        'regions': regions,
        'subregions': subregions
    })
