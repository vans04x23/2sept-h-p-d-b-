from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from patient_portal.models import Appointment
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from .models import Doctor


def index(request):
    return HttpResponse("Welcome to Doctor Portal")

def doctor_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            try:
                # Check if this user has a Doctor profile
                doctor = user.doctor
                login(request, user)
                return redirect('doctor_dashboard')  # make sure your URL name is correct
            except Doctor.DoesNotExist:
                return render(request, 'doctor_portal/loginofdoc.html', {'error': 'You are not a doctor'})
        else:
            return render(request, 'doctor_portal/loginofdoc.html', {'error': 'Invalid credentials'})
    return render(request, 'doctor_portal/loginofdoc.html')




#@login_required
# def doctor_dashboard(request):
#    try:
#        doctor = request.user.doctor
#        return render(request, 'doctor_portal/dashboard.html', {'doctor': doctor})
#    except Doctor.DoesNotExist:
#        return redirect('loginofdoc')  # redirect if not a doctor


@login_required
def doctor_dashboard(request):
    # Get the logged-in doctor
    doctor = Doctor.objects.get(user=request.user)

    # Get all upcoming appointments for this doctor
    appointments = Appointment.objects.filter(doctor=doctor).order_by('date', 'time_slot')

    return render(request, 'doctor_portal/dashboard.html', {
        'doctor': doctor,
        'appointments': appointments
    })