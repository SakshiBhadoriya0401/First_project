from django.shortcuts import render, redirect
import random
from django.core.mail import send_mail
from django.conf import settings
from .forms import RegistrationForm
from django.contrib.auth import login
from .forms import LoginForm
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.views.decorators.csrf import csrf_exempt

User = get_user_model()

def verify_otp(request):
    if request.method == "POST":
        user_otp = request.POST.get("otp")
        if not user_otp:
            messages.error(request, "OTP is required")
            return render(request, "accounts/verify.html")

        stored_otp = request.session.get("otp")
        if stored_otp and str(stored_otp) == str(user_otp):
             
            registration_data = request.session.get('registration_data')
            if registration_data:

                # Create user in database
                user = User.objects.create_user(
                    username=registration_data.get('username'),
                    email=registration_data.get('email'),
                    password=registration_data.get('password'),
                    user_type= registration_data.get('user_type')
                )

            return redirect("login") 
        else:
            messages.error(request, "Invalid or expired OTP")
            return render(request, "accounts/verify.html")

    # For GET request just show the form
    return render(request, "accounts/verify.html")

def register(request):
    form = RegistrationForm(request.POST)

    if request.method == 'POST':
        
        if form.is_valid():
            # Store cleaned form data in session        clean_data = validated form data
                # breakpoint()
                request.session['registration_data'] = form.cleaned_data

                email = form.cleaned_data.get('email')  #Extracts the email field from the cleaned data.This is where the OTP will be sent.

                otp = random.randint(100000, 999999)
                request.session['otp'] = otp

                # Send email
                subject = "Your OTP Code"
                message = f"Your OTP code is {otp}. It will expire in 5 minutes."
                print("-----------otp: ", otp)
                send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email])

                return redirect('verify_otp')
        else:
            print("Form errors:", form.errors)  # <-- This shows why OTP isn't sent
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    form = LoginForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.cleaned_data.get('user')
        login(request, user)
        if user.user_type == "Client":
            return redirect('client_jobs')
        else:
            return redirect('job_list') 

    return render(request, 'accounts/login.html', {'form': form})
@csrf_exempt
def home(request):
    return render(request, 'accounts/home.html')
