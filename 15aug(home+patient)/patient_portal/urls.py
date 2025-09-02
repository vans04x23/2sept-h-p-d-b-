from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('specialty/<int:specialty_id>/', views.doctors_view, name='doctors'),
    path('book/<int:doctor_id>/', views.book_appointment_view, name='book'),
    path('ajax/slots/<int:doctor_id>/', views.ajax_get_slots, name='ajax_slots'),
    
]
