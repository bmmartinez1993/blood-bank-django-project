from django.urls import path
from . import views

urlpatterns = [
    path('search/', views.blood_search, name='blood_search'),
    path('blood-request/', views.blood_request, name='blood_request'),
    path('eligibility-check/', views.eligibility_check, name='eligibility_check'),
    path('donor-registration/', views.donor_registration, name='donor_registration'),
    path('donor-registration-form/', views.donor_registration_form, name='donor_registration_form'),
    path('donation-appointment-details/<int:request_id>/', views.donation_appointment_details_view,
         name='donation_appointment_details'
    ),
    path('blood-pickup-details/<int:request_id>/', views.blood_pickup_details_view, name='blood_pickup_details'),
]
