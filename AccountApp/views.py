from django.shortcuts import render
from django.http import HttpResponse
from AccountApp.models import Doctor,Patient

# Create your views here.
def home(request):
    return HttpResponse(f"<h1>Bienvenue sur notre application de gestion du cabinet médical</h1>")
def doctoer_list(request):
    doctorlist= Doctor.objects.all()
    return render(request, 'AccountApp/doctor_list.html', {'doctorlist': doctorlist})
