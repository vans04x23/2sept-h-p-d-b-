from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Specialty,  Appointment
from datetime import date, timedelta
from doctor_portal.models import Doctor



def home(request):
    return render(request, 'index.html')


# --- Registration (simple, no external form) ---
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()

        if not username or not password:
            messages.error(request, 'Username and password are required.')
            return render(request, 'register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken.')
            return render(request, 'register.html')

        user = User.objects.create_user(username=username, password=password,
                                        first_name=first_name, last_name=last_name, email=email)
        messages.success(request, 'Registration successful — please log in.')
        return redirect('login')

    return render(request, 'register.html')


# --- Login ---
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')


# --- Logout ---
def logout_view(request):
    logout(request)
    return redirect('login')


# --- Dashboard: show first 10 specialties ---
@login_required
def dashboard_view(request):
    specialties = Specialty.objects.all()[:10]
    return render(request, 'dashboard.html', {'specialties': specialties})


# --- List doctors for a specialty ---
@login_required
def doctors_view(request, specialty_id):
    specialty = get_object_or_404(Specialty, id=specialty_id)
    doctors = Doctor.objects.filter(specialty=specialty)
    return render(request, 'doctors.html', {'specialty': specialty, 'doctors': doctors})


# --- AJAX endpoint: return available slots for next 5 days ---
@login_required
def ajax_get_slots(request, doctor_id):
    """
    Returns JSON:
    {
      "days": [
         {"date": "2025-08-08", "slots": ["10:00 AM", ...]},
         ...
      ]
    }
    """
    slots_per_day = ['10:00 AM', '11:00 AM', '2:00 PM', '4:00 PM']
    data = []
    today = date.today()
    for i in range(0, 5):  # next 5 days
        d = today + timedelta(days=i)
        booked_slots = Appointment.objects.filter(doctor_id=doctor_id, date=d).values_list('time_slot', flat=True)
        available = [s for s in slots_per_day if s not in booked_slots]
        data.append({'date': d.isoformat(), 'slots': available})
    return JsonResponse({'days': data})


# --- Book appointment (POST) ---
@login_required
def book_appointment_view(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)

    if request.method == 'POST':
        date_str = request.POST.get('date')
        time_slot = request.POST.get('time_slot')

        if not date_str or not time_slot:
            messages.error(request, 'Please choose a date and time slot.')
            return redirect('book', doctor_id=doctor_id)

        try:
            appt_date = date.fromisoformat(date_str)
        except ValueError:
            messages.error(request, 'Invalid date format.')
            return redirect('book', doctor_id=doctor_id)

        # Check for clashes (redundant with DB unique_together but provides nicer UX)
        if Appointment.objects.filter(doctor=doctor, date=appt_date, time_slot=time_slot).exists():
            messages.error(request, 'Slot already booked — choose another.')
            return redirect('book', doctor_id=doctor_id)

        Appointment.objects.create(patient=request.user, doctor=doctor, date=appt_date, time_slot=time_slot)
        messages.success(request, f'Appointment booked with Dr. {doctor.name} on {appt_date} at {time_slot}. Doctor is ready for consultation.')
        return redirect('dashboard')

    # GET -> render booking page (page will fetch slots via AJAX)
    return render(request, 'book_appointment.html', {'doctor': doctor})


@login_required
def profile_view(request):
    appointments = Appointment.objects.filter(patient=request.user).select_related('doctor').order_by('-date')
    return render(request, 'profile.html', {'appointments': appointments})

@login_required
def cancel_appointment_view(request, appointment_id):
    appt = get_object_or_404(Appointment, id=appointment_id, patient=request.user)
    appt.status = 'Cancelled'
    appt.save()
    messages.success(request, 'Appointment cancelled successfully.')
    return redirect('profile')

def specialty_detail(request, specialty_name):
    specialty = Specialty.objects.get(name=specialty_name)
    doctors = Doctor.objects.filter(specialty=specialty)
    return render(request, 'patient_portal/specialty_detail.html', {
        'specialty': specialty,
        'doctors': doctors
    })