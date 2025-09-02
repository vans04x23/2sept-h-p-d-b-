from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Specialty 
from doctor_portal.models import Doctor

class BasicViewsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='pass123')
        self.spec = Specialty.objects.create(name='Cardiology')
        self.doc = Doctor.objects.create(name='Alice', qualification='MBBS, MD', specialty=self.spec)

    def test_register_page(self):
        resp = self.client.get(reverse('register'))
        self.assertEqual(resp.status_code, 200)

    def test_login_and_dashboard_redirect(self):
        resp = self.client.post(reverse('login'), {'username': 'testuser', 'password': 'pass123'})
        self.assertEqual(resp.status_code, 302)  # redirect to dashboard

    def test_doctors_view_requires_login(self):
        resp = self.client.get(reverse('doctors', args=[self.spec.id]))
        self.assertEqual(resp.status_code, 302)  # redirected to login
