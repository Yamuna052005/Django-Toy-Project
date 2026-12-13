from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from .models import Toy
from rest_framework_simplejwt.tokens import RefreshToken, TokenError


class StoreTests(APITestCase):
    fixtures = ['sample_toys']
    password = 'Summer!8659Toy'

    def setUp(self):
        self.customer = User.objects.create_user('buyer', password=self.password)
        self.admin = User.objects.create_superuser('owner', password=self.password)

    def login(self, name):
        response = self.client.post('/login/', {'username': name, 'password': self.password})
        self.assertEqual(response.status_code, 302)

    def test_customer(self):
        self.login('buyer')
        self.assertNotContains(self.client.get('/'), 'Delete')
        for url in ['/toys/add/', '/toys/1/edit/', '/toys/1/delete/']:
            self.assertEqual(self.client.get(url).status_code, 403)
            self.assertEqual(self.client.post(url).status_code, 403)
        self.assertEqual(Toy.objects.count(), 8)

    def test_admin(self):
        self.login('owner')
        data = dict(name='Train', category='Vehicles', description='Steam train', price=400, stock=5)
        self.assertContains(self.client.get('/'), 'Delete')
        self.client.post('/toys/add/', data)
        toy = Toy.objects.get(name='Train')
        url = '/toys/%s/' % toy.pk
        self.assertContains(self.client.get(url), 'Train')
        data['name'] = 'Express'
        self.client.post(url+'edit/', data)
        self.assertContains(self.client.get(url), 'Express')
        self.assertContains(self.client.get(url+'delete/'), 'Confirm deletion')
        self.client.post(url+'delete/')
        self.assertFalse(Toy.objects.filter(pk=toy.pk).exists())

    def test_registration(self):
        self.client.post('/register/', dict(username='new', email='new@example.com',
                         password1=self.password, password2=self.password, is_staff=True))
        self.assertFalse(User.objects.get(username='new').is_staff)
        self.login('new')

    def test_refresh_logout(self):
        self.login('owner')
        session = self.client.session
        session['access'] = 'expired'
        session.save()
        self.assertContains(self.client.get('/toys/add/'), 'Save toy')
        refresh = self.client.session['refresh']
        self.client.post('/logout/')
        with self.assertRaises(TokenError):
            RefreshToken(refresh)
        self.assertEqual(self.client.get('/toys/add/').status_code, 302)

    def test_api(self):
        for name in ['buyer', 'owner']:
            tokens = self.client.post('/api/login/', dict(username=name, password=self.password)).data
            self.client.credentials(HTTP_AUTHORIZATION='Bearer '+tokens['access'])
            result = self.client.patch('/api/toys/1/', {'price': 100})
            self.assertEqual(result.status_code, 403 if name == 'buyer' else 200)
            result = self.client.delete('/api/toys/1/')
            self.assertEqual(result.status_code, 403 if name == 'buyer' else 204)

    def test_checkout(self):
        self.login('buyer')
        self.client.post('/cart/1/', {'action': 'add'})
        self.assertContains(self.client.get('/cart/'), 'Honey Bear')
        self.client.post('/checkout/', {'address': 'Test street'})
        self.assertContains(self.client.get('/orders/'), 'Honey Bear')
        self.assertEqual(Toy.objects.get(pk=1).stock, 9)


class DemoAdminTests(APITestCase):
    def configure(self):
        from django.core.management import call_command
        from unittest.mock import patch
        from django.contrib.auth.hashers import make_password
        import os

        with patch.dict(os.environ, DEMO_ADMIN_USERNAME="demo_teacher",
                        DEMO_ADMIN_HASH_HEX=make_password("Testing-Example-8273").encode().hex()):
            call_command("create_demo_admin")

    def test_staff_login_and_repeat_start(self):
        self.configure()
        self.configure()
        user = User.objects.get(username="demo_teacher")
        self.assertTrue(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.client.post("/login/", {"username": user.username, "password": "Testing-Example-8273"})
        self.assertEqual(self.client.get("/toys/add/").status_code, 200)

    def test_existing_customer_unchanged(self):
        customer = User.objects.create_user("demo_teacher", password="Existing-Example-8273")
        self.configure()
        customer.refresh_from_db()
        self.assertFalse(customer.is_staff)
        self.assertTrue(customer.check_password("Existing-Example-8273"))


class RoleFlowTests(APITestCase):
    fixtures = ['sample_toys']

    def setUp(self):
        self.buyer = User.objects.create_user('shopper', password='StoreTests-9823')
        self.staff = User.objects.create_user('teacher', password='StoreTests-9823', is_staff=True)

    def sign_in(self, user):
        return self.client.post('/login/', {'username': user.username, 'password': 'StoreTests-9823'})

    def test_inventory_permission(self):
        self.assertEqual(self.client.get('/inventory/').status_code, 302)
        self.sign_in(self.buyer)
        self.assertEqual(self.client.get('/inventory/').status_code, 403)
        self.assertContains(self.client.get('/'), 'Customer · shopper')
        self.client.post('/logout/')
        self.sign_in(self.staff)
        response = self.client.get('/inventory/?q=honey')
        self.assertContains(response, 'Admin · teacher')
        self.assertContains(response, 'Honey Bear')
        self.assertNotContains(response, 'Cherry Racer')

    def test_cart_after_login_and_remove(self):
        for _ in range(2):
            self.client.post('/cart/1/', {'action': 'add'})
        self.assertRedirects(self.sign_in(self.buyer), '/cart/')
        self.client.post('/cart/1/', {'action': 'clear'})
        self.assertContains(self.client.get('/cart/'), 'Your cart is empty.')

    def test_order_isolation_and_rollback(self):
        self.client.force_authenticate(self.buyer)
        data = {'address': 'Sample road', 'items': [{'toy': 1, 'quantity': 2}, {'toy': 2, 'quantity': 500}]}
        self.assertEqual(self.client.post('/api/orders/', data, format='json').status_code, 400)
        self.assertEqual(Toy.objects.get(pk=1).stock, 10)
        data['items'].pop()
        data['total'] = 1
        order = self.client.post('/api/orders/', data, format='json')
        self.assertEqual(order.status_code, 201)
        self.assertEqual(order.data['total'], '998.00')
        self.client.force_authenticate(self.staff)
        self.assertEqual(self.client.get('/api/orders/').data, [])
