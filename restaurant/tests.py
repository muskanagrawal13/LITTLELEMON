from django.test import TestCase, Client
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token
from .models import Menu, Booking
from datetime import datetime


class MenuTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

        Menu.objects.create(title='Greek Salad', price=12.00, inventory=10)
        Menu.objects.create(title='Bruschetta', price=5.00, inventory=20)
        Menu.objects.create(title='Grilled Fish', price=20.00, inventory=8)
        Menu.objects.create(title='Lemon Dessert', price=8.00, inventory=15)

    def test_get_all_menu_items(self):
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 4)

    def test_get_single_menu_item(self):
        menu = Menu.objects.get(title='Greek Salad')
        response = self.client.get(f'/api/menu/{menu.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Greek Salad')

    def test_create_menu_item(self):
        data = {'title': 'Pasta', 'price': 15.00, 'inventory': 12}
        response = self.client.post('/api/menu/', data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Menu.objects.count(), 5)

    def test_update_menu_item(self):
        menu = Menu.objects.get(title='Bruschetta')
        data = {'title': 'Bruschetta', 'price': 6.00, 'inventory': 20}
        response = self.client.put(f'/api/menu/{menu.id}/', data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(float(response.data['price']), 6.00)

    def test_delete_menu_item(self):
        menu = Menu.objects.get(title='Grilled Fish')
        response = self.client.delete(f'/api/menu/{menu.id}/')
        self.assertEqual(response.status_code, 204)
        self.assertEqual(Menu.objects.count(), 3)


class BookingTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser2', password='testpass123')
        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

        Booking.objects.create(
            name='John', no_of_guests=2,
            booking_date=datetime(2024, 12, 25, 19, 0, 0)
        )

    def test_get_all_bookings(self):
        response = self.client.get('/api/tables/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_create_booking(self):
        data = {
            'name': 'Alice',
            'no_of_guests': 4,
            'booking_date': '2024-12-26T20:00:00Z'
        }
        response = self.client.post('/api/tables/', data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Booking.objects.count(), 2)

    def test_unauthenticated_access(self):
        unauthenticated_client = APIClient()
        response = unauthenticated_client.get('/api/menu/')
        self.assertEqual(response.status_code, 401)
