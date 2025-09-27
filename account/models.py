from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    photo = models.ImageField(
           upload_to='photo/profile/%Y/%m/%d/', null=True, blank=True)
    about = models.CharField(max_length=255, null=True, blank=True)
    
