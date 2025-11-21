@echo off
echo ===================================
echo Django CRM Setup Script
echo ===================================
echo.

if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing dependencies...
pip install -r requirements.txt

echo Running migrations...
python manage.py makemigrations
python manage.py migrate

echo Populating database with test data...
echo This may take 2-5 minutes...
python manage.py populate_data

echo.
echo ===================================
echo Setup completed successfully!
echo ===================================
echo.
echo To start the server, run:
echo   venv\Scripts\activate.bat
echo   python manage.py runserver
echo.
echo Then visit: http://localhost:8000
echo.
echo Login credentials:
echo   Admin: admin / admin123
echo   Sales Rep 1: rep1 / rep123
echo   Sales Rep 2: rep2 / rep123
echo   Sales Rep 3: rep3 / rep123
echo.
pause