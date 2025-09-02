from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from patient_portal import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('login/', lambda request: redirect('login')),  # Redirect root to login
    path('register/', lambda request: redirect('register')),
    path('patient/', include('patient_portal.urls')),     # Include app URLs
    path('doctor/', include('doctor_portal.urls')),
]
