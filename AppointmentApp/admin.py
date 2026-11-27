from django.contrib import admin
from AppointmentApp.models import Appointment
# Register your models here.
admin.site.register(Appointment)
class AppointmentAdminPersonaliser(admin.ModelAdmin):
    pass