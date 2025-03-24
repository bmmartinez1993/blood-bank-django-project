from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page_view, name='home'),
    path('eligibility/', views.eligibility_page_view, name='eligibility'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
]
