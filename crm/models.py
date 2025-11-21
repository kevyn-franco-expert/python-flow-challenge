from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class User(AbstractUser):
    is_sales_rep = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'users'
        ordering = ['username']

    def __str__(self):
        return f"{self.get_full_name() or self.username}"


class Company(models.Model):
    name = models.CharField(max_length=255, unique=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'companies'
        verbose_name_plural = 'Companies'
        ordering = ['name']

    def __str__(self):
        return self.name


class Customer(models.Model):
    first_name = models.CharField(max_length=100, db_index=True)
    last_name = models.CharField(max_length=100, db_index=True)
    birth_date = models.DateField(db_index=True)
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='customers'
    )
    sales_rep = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='customers'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'customers'
        ordering = ['last_name', 'first_name']
        indexes = [
            models.Index(fields=['last_name', 'first_name']),
            models.Index(fields=['birth_date']),
            models.Index(fields=['company', 'sales_rep']),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_latest_interaction(self):
        return self.interactions.order_by('-interaction_date').first()


class Interaction(models.Model):
    INTERACTION_TYPES = [
        ('Call', 'Phone Call'),
        ('Email', 'Email'),
        ('SMS', 'SMS'),
        ('Facebook', 'Facebook'),
        ('WhatsApp', 'WhatsApp'),
        ('Meeting', 'Meeting'),
        ('LinkedIn', 'LinkedIn'),
        ('Twitter', 'Twitter'),
    ]

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='interactions'
    )
    interaction_type = models.CharField(
        max_length=50,
        choices=INTERACTION_TYPES,
        db_index=True
    )
    interaction_date = models.DateTimeField(default=timezone.now, db_index=True)
    notes = models.TextField(blank=True)

    class Meta:
        db_table = 'interactions'
        ordering = ['-interaction_date']
        indexes = [
            models.Index(fields=['customer', '-interaction_date']),
            models.Index(fields=['interaction_type', '-interaction_date']),
        ]

    def __str__(self):
        return f"{self.interaction_type} - {self.customer} - {self.interaction_date}"