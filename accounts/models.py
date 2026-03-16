from django.db import models
from django.contrib.auth.models import AbstractUser
from .choice import USER_TYPE

class User(AbstractUser):
    user_type = models.CharField(max_length=20, choices=USER_TYPE,default="client")
    # password = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    otp = models.CharField(max_length=6, blank=True, null=True)
    first_name = models.CharField(max_length=100)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.username

