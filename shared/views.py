from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect

from .forms import SignUpForm


def home_page_view(request):
    return render(request, 'shared/index.html')


def eligibility_page_view(request):
    return render(request, 'shared/eligibility.html')


def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            messages.success(request, 'Account created successfully.')
            form.save()
            context = {
                'message': "Your account has been created successfully.",
                'alert_type': 'success',
                'action_url': 'login',
                'action': 'Login to account',
            }
            return render(request, 'shared/status.html', context)
        else:
            messages.error(request, 'Please fill the form correctly.')

    else:
        form = SignUpForm()

    return render(request, 'shared/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome, {username}!')
                return redirect('/')
            else:
                messages.error(request, 'Invalid credentials. Please try again.')
        else:
            messages.error(request, 'Invalid credentials. Please try again.')
    else:
        form = AuthenticationForm()

    return render(request, 'shared/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')


def profile_view(request):
    blood_requests = request.user.blood_requests.all()
    donor_registrations = request.user.donor_registrations.all()
    return render(
        request,
        'shared/profile.html',
        {
            'user': request.user,
            'blood_requests': blood_requests,
            'donor_registrations': donor_registrations
     })
