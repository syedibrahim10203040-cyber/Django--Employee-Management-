@echo off
echo Starting Employee Management System...
echo.
echo Employee Management System will be available at:
echo http://127.0.0.1:8001/
echo or
echo http://127.0.0.1:8001/employee-management/
echo.
echo Press Ctrl+C to stop the server
echo.
python manage.py runserver 8001
pause
