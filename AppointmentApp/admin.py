from django.contrib import admin

from AppointmentApp.models import Appointment

@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    list_display = (
    'id',  'status',
    'appointment_date',
    'doctor', 'patient',
    )
    list_filter = ('status',) 
    list_editable = ('status',)
    search_fields = ('duration_minutes',
    'doctor__username',)
    list_per_page = 1
    ordering = ('appointment_date',)
# décroissant : ('-appointment_date',)