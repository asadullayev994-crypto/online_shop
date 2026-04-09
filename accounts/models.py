from django.db import models
from django.contrib.auth.models import AbstractBaseUser

class Customere(AbstractBaseUser):
    username = None
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=100)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ("full_name")
    
    def __str__(self):
        return self.email


