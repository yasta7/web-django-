from django.contrib import admin
from AccountApp.models import User,Doctor,Patient,Specialty
from AppointmentApp.models import Appointment


# Register your models here.

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    pass



#ajouter le formulaire 
#class appointmentAdmin(admin.TabularInline):
class appointmentAdmin(admin.StackedInline):
    model = Appointment
    extra = 1

class DoctorAdmin(admin.ModelAdmin):
    inlines = [appointmentAdmin]



admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Specialty)