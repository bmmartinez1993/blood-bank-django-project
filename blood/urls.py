from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.blood_search, name='blood_search'),
    path('blood-request/', views.blood_request, name='blood_request'),
    path('donor-registration/', views.donor_registration, name='donor_registration'),
]
