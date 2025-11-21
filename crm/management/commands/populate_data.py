from django.core.management.base import BaseCommand
from django.db import transaction
from faker import Faker
import random
from datetime import datetime, timedelta
from crm.models import User, Company, Customer, Interaction


class Command(BaseCommand):
    help = 'Populate database with test data'

    def add_arguments(self, parser):
        parser.add_argument(
            '--customers',
            type=int,
            default=1000,
            help='Number of customers to create'
        )
        parser.add_argument(
            '--interactions-per-customer',
            type=int,
            default=500,
            help='Number of interactions per customer'
        )

    def handle(self, *args, **options):
        fake = Faker()
        num_customers = options['customers']
        interactions_per_customer = options['interactions_per_customer']

        self.stdout.write('Starting data population...')

        with transaction.atomic():
            self.stdout.write('Creating admin user...')
            admin, created = User.objects.get_or_create(
                username='admin',
                defaults={
                    'email': 'admin@crm.com',
                    'first_name': 'Admin',
                    'last_name': 'User',
                    'is_staff': True,
                    'is_superuser': True,
                    'is_sales_rep': False,
                }
            )
            if created:
                admin.set_password('admin123')
                admin.save()
                self.stdout.write(self.style.SUCCESS('Admin user created'))

            self.stdout.write('Creating sales representatives...')
            sales_reps = []
            for i in range(1, 4):
                rep, created = User.objects.get_or_create(
                    username=f'rep{i}',
                    defaults={
                        'email': f'rep{i}@crm.com',
                        'first_name': fake.first_name(),
                        'last_name': fake.last_name(),
                        'is_staff': False,
                        'is_superuser': False,
                        'is_sales_rep': True,
                    }
                )
                if created:
                    rep.set_password('rep123')
                    rep.save()
                sales_reps.append(rep)

            self.stdout.write(
                self.style.SUCCESS(f'Created {len(sales_reps)} sales reps')
            )

            self.stdout.write('Creating companies...')
            companies = []
            for _ in range(50):
                company, _ = Company.objects.get_or_create(
                    name=fake.company()
                )
                companies.append(company)

            self.stdout.write(
                self.style.SUCCESS(f'Created {len(companies)} companies')
            )

            self.stdout.write(f'Creating {num_customers} customers...')
            customers = []
            batch_size = 100

            for i in range(0, num_customers, batch_size):
                batch = []
                for _ in range(min(batch_size, num_customers - i)):
                    customer = Customer(
                        first_name=fake.first_name(),
                        last_name=fake.last_name(),
                        birth_date=fake.date_of_birth(
                            minimum_age=18,
                            maximum_age=80
                        ),
                        company=random.choice(companies),
                        sales_rep=random.choice(sales_reps),
                    )
                    batch.append(customer)

                Customer.objects.bulk_create(batch)
                customers.extend(batch)

                if (i + batch_size) % 500 == 0:
                    self.stdout.write(f'  Created {i + batch_size} customers...')

            self.stdout.write(
                self.style.SUCCESS(f'Created {len(customers)} customers')
            )

            customers = list(Customer.objects.all())

            self.stdout.write(
                f'Creating {interactions_per_customer} interactions '
                f'per customer...'
            )

            interaction_types = [
                'Call', 'Email', 'SMS', 'Facebook',
                'WhatsApp', 'Meeting', 'LinkedIn', 'Twitter'
            ]

            total_interactions = 0
            batch_size = 1000

            for customer in customers:
                interactions = []
                for _ in range(interactions_per_customer):
                    days_ago = random.randint(0, 365)
                    interaction = Interaction(
                        customer=customer,
                        interaction_type=random.choice(interaction_types),
                        interaction_date=datetime.now() - timedelta(
                            days=days_ago,
                            hours=random.randint(0, 23),
                            minutes=random.randint(0, 59)
                        ),
                        notes=fake.sentence() if random.random() > 0.7 else ''
                    )
                    interactions.append(interaction)

                    if len(interactions) >= batch_size:
                        Interaction.objects.bulk_create(interactions)
                        total_interactions += len(interactions)
                        interactions = []

                        if total_interactions % 10000 == 0:
                            self.stdout.write(
                                f'  Created {total_interactions} interactions...'
                            )

                if interactions:
                    Interaction.objects.bulk_create(interactions)
                    total_interactions += len(interactions)

            self.stdout.write(
                self.style.SUCCESS(
                    f'Created {total_interactions} interactions'
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                '\nData population completed successfully!\n'
                'Login credentials:\n'
                '  Admin: admin / admin123\n'
                '  Sales Rep 1: rep1 / rep123\n'
                '  Sales Rep 2: rep2 / rep123\n'
                '  Sales Rep 3: rep3 / rep123'
            )
        )