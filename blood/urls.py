from django.urls import path
from . import views

urlpatterns = [
    path('', views.blood_list, name='blood_list'),
    path('blood-request/', views.blood_request, name='blood_request'),
    path('donor-registration/', views.donor_registration, name='donor_registration'),
]
