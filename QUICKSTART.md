# Quick Start Guide

## Fastest Way to Run

### Option 1: Automated Setup (Recommended)

**Linux/Mac:**
```bash
./setup.sh
source venv/bin/activate
python manage.py runserver
```

**Windows:**
```bash
setup.bat
venv\Scripts\activate.bat
python manage.py runserver
```

### Option 2: Manual Setup

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate.bat  # Windows

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Populate data (takes 2-5 minutes)
python manage.py populate_data

# Start server
python manage.py runserver
```

### Option 3: Docker

```bash
docker-compose up
```

## Access the Application

Open browser: **http://localhost:8000**

## Login Credentials

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |
| Sales Rep 1 | rep1 | rep123 |
| Sales Rep 2 | rep2 | rep123 |
| Sales Rep 3 | rep3 | rep123 |

## What's Included

- ✅ 1 Admin user
- ✅ 3 Sales representatives
- ✅ 50 Companies
- ✅ 1,000 Customers
- ✅ 500,000 Interactions

## Key Features to Test

1. **Search**: Type customer name or company
2. **Birthday Filter**: Select "This Week" or "This Month"
3. **Sorting**: Click sort buttons (Name, Company, Birthday, Last Interaction)
4. **Role-Based Access**: 
   - Admin sees all customers
   - Sales reps see only their customers

## Admin Panel

Access: **http://localhost:8000/admin**
- Username: admin
- Password: admin123

## Troubleshooting

**Port already in use?**
```bash
python manage.py runserver 8080
```

**Need to reset data?**
```bash
rm db.sqlite3
python manage.py migrate
python manage.py populate_data
```

**Dependencies issues?**
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

## Project Structure

```
├── config/          # Django settings
├── crm/            # Main app
│   ├── models.py   # Database models
│   ├── views.py    # Business logic
│   ├── filters.py  # Search/filter logic
│   └── templates/  # HTML templates
├── manage.py       # Django CLI
└── README.md       # Full documentation
```

## Next Steps

- Read [README.md](README.md) for detailed documentation
- Explore the admin panel
- Test filtering and sorting
- Review the code architecture

---

**Need help?** Check the full [README.md](README.md) for detailed instructions.