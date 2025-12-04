from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Property

User = get_user_model()

class PropertyTests(TestCase):
    def setUp(self):
        # Create users
        self.agent = User.objects.create_user(username='agent', password='password', role='AGENT')
        self.client_user = User.objects.create_user(username='client', password='password', role='CLIENT')
        
        # Create property
        self.property = Property.objects.create(
            title='Test Property',
            description='Test Description',
            price=100000,
            location='Test Location',
            property_type='SALE',
            status='AVAILABLE',
            agent=self.agent
        )
        
        self.client = Client()

    def test_property_list_view(self):
        response = self.client.get(reverse('properties:property_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Property')

    def test_property_detail_view(self):
        response = self.client.get(reverse('properties:property_detail', args=[self.property.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Property')

    def test_agent_dashboard_access(self):
        # Test as agent
        self.client.login(username='agent', password='password')
        response = self.client.get(reverse('properties:agent_dashboard'))
        self.assertEqual(response.status_code, 200)
        
        # Test as client (should be denied/redirected)
        self.client.logout()
        self.client.login(username='client', password='password')
        response = self.client.get(reverse('properties:agent_dashboard'))
        self.assertEqual(response.status_code, 302) # Redirects

    def test_create_property(self):
        self.client.login(username='agent', password='password')
        response = self.client.post(reverse('properties:property_create'), {
            'title': 'New Property',
            'description': 'New Description',
            'price': 200000,
            'location': 'New Location',
            'property_type': 'RENT',
            'status': 'AVAILABLE'
        })
        self.assertEqual(Property.objects.count(), 2)
