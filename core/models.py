from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    rolechoice=(
        ('citizen','Citizen'),
        ('admin','Admin'),
        ('worker','Worker'),
    )
    role=models.CharField(max_length=20,choices=rolechoice)


