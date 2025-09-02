from django.urls import path
from . import views


urlpatterns = [
    # example route
    path('', views.index, name='index'),
    path('loginofdoc/', views.doctor_login, name='doctor_login'),
    path('dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
]
