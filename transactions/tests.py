from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from properties.models import Property
from .models import Transaction

User = get_user_model()

class TransactionTests(TestCase):
    def setUp(self):
        self.agent = User.objects.create_user(username='agent', password='password', role='AGENT')
        self.client_user = User.objects.create_user(username='client', password='password', role='CLIENT')
        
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

    def test_create_transaction(self):
        self.client.login(username='client', password='password')
        
        # Post to create transaction
        response = self.client.post(reverse('transactions:create_transaction', args=[self.property.pk]))
        
        # Check redirection to detail
        self.assertEqual(response.status_code, 302)
        
        # Check transaction created
        self.assertEqual(Transaction.objects.count(), 1)
        transaction = Transaction.objects.first()
        self.assertEqual(transaction.user, self.client_user)
        self.assertEqual(transaction.property, self.property)
        self.assertEqual(transaction.status, 'COMPLETED')
        
        # Check property status updated
        self.property.refresh_from_db()
        self.assertEqual(self.property.status, 'SOLD')

    def test_transaction_history(self):
        self.client.login(username='client', password='password')
        Transaction.objects.create(user=self.client_user, property=self.property, amount=100000, status='COMPLETED')
        
        response = self.client.get(reverse('transactions:transaction_history'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Property')
