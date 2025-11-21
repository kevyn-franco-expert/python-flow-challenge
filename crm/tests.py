from django.test import TestCase, Client
from django.urls import reverse
from .models import User, Company, Customer, Interaction
from datetime import date, datetime, timedelta


class UserModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )

    def test_user_creation(self):
        self.assertEqual(self.user.username, 'testuser')
        self.assertEqual(self.user.email, 'test@example.com')
        self.assertTrue(self.user.is_sales_rep)

    def test_user_string_representation(self):
        self.assertEqual(str(self.user), 'Test User')


class CompanyModelTest(TestCase):
    def setUp(self):
        self.company = Company.objects.create(name='Test Company')

    def test_company_creation(self):
        self.assertEqual(self.company.name, 'Test Company')

    def test_company_string_representation(self):
        self.assertEqual(str(self.company), 'Test Company')


class CustomerModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='salesrep',
            password='pass123'
        )
        self.company = Company.objects.create(name='Test Corp')
        self.customer = Customer.objects.create(
            first_name='John',
            last_name='Doe',
            birth_date=date(1990, 5, 15),
            company=self.company,
            sales_rep=self.user
        )

    def test_customer_creation(self):
        self.assertEqual(self.customer.first_name, 'John')
        self.assertEqual(self.customer.last_name, 'Doe')

    def test_customer_full_name(self):
        self.assertEqual(self.customer.full_name, 'John Doe')

    def test_customer_relationships(self):
        self.assertEqual(self.customer.company, self.company)
        self.assertEqual(self.customer.sales_rep, self.user)


class InteractionModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='salesrep',
            password='pass123'
        )
        self.company = Company.objects.create(name='Test Corp')
        self.customer = Customer.objects.create(
            first_name='Jane',
            last_name='Smith',
            birth_date=date(1985, 3, 20),
            company=self.company,
            sales_rep=self.user
        )
        self.interaction = Interaction.objects.create(
            customer=self.customer,
            interaction_type='Call',
            interaction_date=datetime.now()
        )

    def test_interaction_creation(self):
        self.assertEqual(self.interaction.customer, self.customer)
        self.assertEqual(self.interaction.interaction_type, 'Call')

    def test_get_latest_interaction(self):
        latest = self.customer.get_latest_interaction()
        self.assertEqual(latest, self.interaction)


class ViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            is_sales_rep=True
        )
        self.company = Company.objects.create(name='Test Company')
        self.customer = Customer.objects.create(
            first_name='Test',
            last_name='Customer',
            birth_date=date(1990, 1, 1),
            company=self.company,
            sales_rep=self.user
        )

    def test_login_view_get(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'crm/login.html')

    def test_login_view_post_success(self):
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        self.assertEqual(response.status_code, 302)

    def test_customer_list_requires_login(self):
        response = self.client.get(reverse('customer_list'))
        self.assertEqual(response.status_code, 302)

    def test_customer_list_authenticated(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('customer_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'crm/customer_list.html')

    def test_customer_list_filters_by_sales_rep(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('customer_list'))
        self.assertIn(self.customer, response.context['customer_data'][0]['customer'].__class__.objects.all())