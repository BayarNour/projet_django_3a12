from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError 
class User(AbstractUser):
    pass



class Speciality(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)  # rempli à la création
    updated_at = models.DateTimeField(auto_now=True)      # mis à jour à chaque save()

    def __str__(self):
        return self.name


class Doctor(User):
    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)]
    )

    phone_number = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                regex=r"^\d{8}$",
                message="Le téléphone doit contenir 8 chiffres."
            )
        ]
    )

    specialties = models.ManyToManyField(
        Speciality,
        related_name='doctors'
    )


def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("Date invalide")  


class Patient(User):
 class Meta:
    verbose_name = 'Patient'
    verbose_name_plural = 'Patients'
 license_number=models.CharField(max_length=8,unique=True)
 phone=models.CharField(max_length=8, validators=[RegexValidator(
    regex=r"^\d{8}$",
    message="Le téléphone doit contenir 8 chiffres."
 )] )
 birth_date = models.DateField(validators=[validate_past_date]
)