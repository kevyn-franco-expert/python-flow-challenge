#!/bin/bash

echo "==================================="
echo "Django CRM Setup Script"
echo "==================================="
echo ""

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Running migrations..."
python manage.py makemigrations
python manage.py migrate

echo "Populating database with test data..."
echo "This may take 2-5 minutes..."
python manage.py populate_data

echo ""
echo "==================================="
echo "Setup completed successfully!"
echo "==================================="
echo ""
echo "To start the server, run:"
echo "  source venv/bin/activate"
echo "  python manage.py runserver"
echo ""
echo "Then visit: http://localhost:8000"
echo ""
echo "Login credentials:"
echo "  Admin: admin / admin123"
echo "  Sales Rep 1: rep1 / rep123"
echo "  Sales Rep 2: rep2 / rep123"
echo "  Sales Rep 3: rep3 / rep123"
echo ""