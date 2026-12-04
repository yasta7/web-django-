from django.contrib import admin
from AppointmentApp.models import Appointment


@admin.action(description='Marquer les rendez-vous sélectionnés comme Confirmés')
def confirm_appointments(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


@admin.action(description='Marquer les rendez-vous sélectionnés comme annulés')
def cancel_appointments(modeladmin, request, queryset):
    queryset.update(status='CANCELLED')





@admin.register(Appointment)
class AppointmentAdminPersonaliser(admin.ModelAdmin):
    actions = [confirm_appointments, cancel_appointments]
    list_display = ('reason', 'status', 'appointment_date', 'doctor', 'patient')
    list_filter = ('status', 'doctor', 'appointment_date')
    search_fields = ('reason', 'status')
    ordering = ('-appointment_date',)
    list_per_page = 2
    list_editable = ('status','appointment_date')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
    ('Médecin / Patient', {'fields': ('doctor', 'patient')}),
    ('Informations du RDV', {'fields': ('reason', 'status')}),
    ('Date et durée', {'fields': ('appointment_date', 'duration_minutes')}),
)
        
    