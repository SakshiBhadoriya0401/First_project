from django.urls import path
from .views import  register, login_view, home, verify_otp

urlpatterns = [
    path('', home, name='home'),
    path("login/",login_view, name ="login"),
    path("register/",register, name ="register"),
    path("verify_otp/",verify_otp, name ="verify_otp")
]