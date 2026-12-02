
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Doctor, Patient, Speciality, User



@admin.register(Doctor)
class DoctorAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'first_name',
        'last_name',
        'license_number',
        'phone_number',
    )

    list_filter = ('specialties',)

    search_fields = (
        'first_name',
        'last_name',
        'license_number',
    )

    list_per_page = 2

    ordering = ('last_name',)

@admin.register(Patient)
class PatientAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'first_name',
        'last_name',
        'license_number',
        'phone',
        'birth_date',
    )

    list_filter = ('birth_date',)

    search_fields = (
        'first_name',
        'last_name',
        'license_number',
    )

    list_per_page = 2

    ordering = ('last_name',)


@admin.register(Speciality)
class SpecialityAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
    )

    search_fields = ('name',)

    list_per_page = 2

    ordering = ('name',)


admin.site.register(User, UserAdmin)
