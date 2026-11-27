from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator , MaxLengthValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
number_validator = RegexValidator(
    regex=r'^\d{8}$',
    message= "il doit contenir 8 chiffres."
    )
def birth_date_validator(date):
    if date >= timezone.localdate():
        raise ValidationError("La date de naissance ne peut pas être dans le futur.")

    
class User(AbstractUser):
    pass


class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True,blank=False , validators=[MinLengthValidator(6),MaxLengthValidator(6)])
    phone = models.CharField(max_length=8, unique=True,validators=[number_validator])
    specialties = models.ManyToManyField('AccountApp.Specialty',related_name='doctors')

    
   
class Patient(User): 
    national_id = models.CharField(max_length=8, unique=True,validators=[number_validator])
    phone = models.CharField(max_length=8, unique=True,validators=[number_validator])
    birth_date = models.DateField(validators=[birth_date_validator])


class Specialty(models.Model):
    name = models.CharField(max_length=50,blank=False)