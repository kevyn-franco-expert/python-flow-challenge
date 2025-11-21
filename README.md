# Django CRM System

A robust, scalable Customer Relationship Management (CRM) system built with Django, featuring efficient data handling for large datasets and comprehensive filtering capabilities.

## Features

- **User Management**: Admin and sales representative roles with appropriate permissions
- **Customer Management**: Track 1,000+ customers with company associations
- **Interaction Tracking**: 500,000+ interactions (calls, emails, SMS, social media)
- **Advanced Filtering**: Search by name, company, birthday periods
- **Smart Sorting**: Sort by name, company, birthday, or last interaction
- **Performance Optimized**: Database indexing and query optimization for large datasets
- **Responsive UI**: Clean, professional interface with intuitive navigation

## Technical Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite (easily switchable to PostgreSQL)
- **Frontend**: Django Templates with modern CSS
- **Data Generation**: Faker library for realistic test data
- **Filtering**: django-filter for advanced query capabilities

## Architecture Highlights

### Database Design
- Optimized indexes on frequently queried fields
- Foreign key relationships with proper cascading
- Custom User model extending AbstractUser
- Efficient bulk operations for data population

### Performance Optimizations
- `select_related()` for foreign key optimization
- `prefetch_related()` for reverse foreign key queries
- Database indexes on search and filter fields
- Batch processing for bulk data operations

### Security
- Password hashing with Django's built-in system
- CSRF protection enabled
- Login required decorators for protected views
- Role-based access control (admin vs sales rep)

## Quick Start

### Prerequisites

- Python 3.8+
- pip
- virtualenv (recommended)

### Installation

1. **Clone the repository**
```bash
cd python-challenge-django
```

2. **Create and activate virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
cp .env.example .env
# Edit .env with your settings (optional for development)
```

5. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Populate database with test data**
```bash
python manage.py populate_data
```

This command creates:
- 1 admin user
- 3 sales representatives
- 50 companies
- 1,000 customers
- 500,000 interactions (500 per customer)

**Note**: Data population may take 2-5 minutes depending on your system.

7. **Run the development server**
```bash
python manage.py runserver
```

8. **Access the application**
- Open browser: http://localhost:8000
- Login with test credentials (see below)

## Test Credentials

### Admin Account
- **Username**: admin
- **Password**: admin123
- **Access**: Can view all customers across all sales reps

### Sales Representatives
- **Username**: rep1, rep2, rep3
- **Password**: rep123
- **Access**: Can only view their assigned customers

## Usage Guide

### Customer List View

The main CRM interface provides:

1. **Search**: Find customers by name or company
2. **Birthday Filter**: 
   - Today
   - This Week
   - This Month
   - Next Week
3. **Company Filter**: Filter by specific company
4. **Sales Rep Filter**: (Admin only) Filter by sales representative
5. **Sorting Options**:
   - Name (alphabetical)
   - Company (alphabetical)
   - Birthday (chronological)
   - Last Interaction (most recent first)

### Customer Information Display

Each customer row shows:
- Full name
- Company name
- Birthday (formatted as "February 5")
- Last interaction (e.g., "2 days ago (Phone)")
- Sales representative (admin view only)

## Project Structure

```
python-challenge-django/
├── config/                 # Django project settings
│   ├── settings.py        # Main configuration
│   ├── urls.py            # Root URL configuration
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
├── crm/                   # Main CRM application
│   ├── management/        # Custom management commands
│   │   └── commands/
│   │       └── populate_data.py
│   ├── templates/         # HTML templates
│   │   └── crm/
│   │       ├── base.html
│   │       ├── login.html
│   │       └── customer_list.html
│   ├── models.py          # Database models
│   ├── views.py           # View logic
│   ├── filters.py         # Filter definitions
│   ├── admin.py           # Admin interface
│   └── urls.py            # App URL configuration
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Database Schema

### Users
- Custom user model extending Django's AbstractUser
- Fields: username, email, password, first_name, last_name, is_sales_rep
- Indexes: username (unique)

### Companies
- Fields: name, created_at, updated_at
- Indexes: name (unique)

### Customers
- Fields: first_name, last_name, birth_date, company_id, sales_rep_id
- Indexes: name fields, birth_date, company+sales_rep composite
- Relationships: Many-to-One with Company and User

### Interactions
- Fields: customer_id, interaction_type, interaction_date, notes
- Indexes: customer+date composite, type+date composite
- Relationship: Many-to-One with Customer
- Types: Call, Email, SMS, Facebook, WhatsApp, Meeting, LinkedIn, Twitter

## Performance Considerations

### Query Optimization
- All list views use `select_related()` for foreign keys
- Interaction queries use `prefetch_related()` with limits
- Database indexes on all frequently filtered fields

### Scalability
- Bulk operations for data insertion
- Pagination ready (can be added if needed)
- Database-agnostic design (easy PostgreSQL migration)

### Data Volume Handling
- Tested with 500,000+ interactions
- Efficient query patterns prevent N+1 problems
- Optimized for both read and write operations

## Docker Support

### Build and run with Docker

```bash
docker build -t django-crm .
docker run -p 8000:8000 django-crm
```

### Using Docker Compose

```bash
docker-compose up
```

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Superuser
```bash
python manage.py createsuperuser
```

### Accessing Admin Interface
- URL: http://localhost:8000/admin
- Login with admin credentials

### Custom Data Population
```bash
# Custom number of customers
python manage.py populate_data --customers 500

# Custom interactions per customer
python manage.py populate_data --interactions-per-customer 100
```

## Production Deployment

### Environment Variables
Set these in production:
- `SECRET_KEY`: Strong random secret key
- `DEBUG`: False
- `ALLOWED_HOSTS`: Your domain names
- `DATABASE_URL`: PostgreSQL connection string (recommended)

### Static Files
```bash
python manage.py collectstatic
```

### Database Migration
For PostgreSQL:
1. Update `DATABASES` in settings.py
2. Install `psycopg2-binary`
3. Run migrations

### WSGI Server
Use Gunicorn (included in requirements):
```bash
gunicorn config.wsgi:application
```

## API Endpoints

- `/` - Customer list (requires authentication)
- `/login/` - User login
- `/logout/` - User logout
- `/admin/` - Django admin interface

## Contributing

This is a technical challenge project. For production use:
1. Add comprehensive test coverage
2. Implement pagination for large datasets
3. Add API endpoints (Django REST Framework)
4. Enhance security measures
5. Add logging and monitoring
6. Implement caching (Redis)

## License

This project is created as a technical challenge demonstration.

## Contact

For questions or clarifications about this implementation, please contact the development team.

---

**Built with Django** | **Optimized for Performance** | **Production-Ready Architecture**