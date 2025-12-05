#!/usr/bin/env python
"""
Script to create sample employee data for demonstration
Run this script to populate your database with sample employees
"""

import os
import sys
import django
from datetime import date, timedelta
import random

# Setup Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crud_project.settings')
django.setup()

from crud_app.models import Employee

def create_sample_employees():
    """Create sample employee data"""
    
    # Sample data
    departments = [
        'Engineering', 'Marketing', 'Sales', 'Human Resources', 
        'Finance', 'Operations', 'Customer Support', 'Product Management'
    ]
    
    positions = {
        'Engineering': ['Software Engineer', 'Senior Developer', 'DevOps Engineer', 'QA Engineer', 'Tech Lead'],
        'Marketing': ['Marketing Manager', 'Content Creator', 'SEO Specialist', 'Brand Manager', 'Digital Marketer'],
        'Sales': ['Sales Representative', 'Account Manager', 'Sales Director', 'Business Development', 'Sales Coordinator'],
        'Human Resources': ['HR Manager', 'Recruiter', 'HR Coordinator', 'Training Specialist', 'HR Director'],
        'Finance': ['Financial Analyst', 'Accountant', 'Finance Manager', 'Controller', 'CFO'],
        'Operations': ['Operations Manager', 'Process Analyst', 'Operations Coordinator', 'Logistics Manager'],
        'Customer Support': ['Support Representative', 'Support Manager', 'Technical Support', 'Customer Success'],
        'Product Management': ['Product Manager', 'Product Owner', 'UX Designer', 'Product Analyst']
    }
    
    first_names = [
        'John', 'Jane', 'Michael', 'Sarah', 'David', 'Emily', 'Robert', 'Lisa',
        'James', 'Maria', 'William', 'Jennifer', 'Richard', 'Linda', 'Joseph', 'Elizabeth',
        'Thomas', 'Barbara', 'Christopher', 'Susan', 'Daniel', 'Jessica', 'Paul', 'Ashley',
        'Mark', 'Kimberly', 'Donald', 'Amy', 'Steven', 'Donna', 'Andrew', 'Carol'
    ]
    
    last_names = [
        'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis',
        'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas',
        'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson', 'White',
        'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson', 'Walker', 'Young'
    ]
    
    # Clear existing data
    Employee.objects.all().delete()
    print("Cleared existing employee data")
    
    employees_created = 0
    
    for i in range(50):  # Create 50 sample employees
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        department = random.choice(departments)
        position = random.choice(positions[department])
        
        # Generate email
        email = f"{first_name.lower()}.{last_name.lower()}@company.com"
        
        # Generate phone
        phone = f"({random.randint(100, 999)}) {random.randint(100, 999)}-{random.randint(1000, 9999)}"
        
        # Generate salary based on position level
        base_salary = 50000
        if 'Senior' in position or 'Lead' in position or 'Manager' in position:
            base_salary = 80000
        elif 'Director' in position or 'CFO' in position:
            base_salary = 120000
        
        salary = base_salary + random.randint(-10000, 20000)
        
        # Generate hire date (last 2 years)
        start_date = date.today() - timedelta(days=730)
        random_days = random.randint(0, 730)
        hire_date = start_date + timedelta(days=random_days)
        
        # 90% chance of being active
        is_active = random.choice([True] * 9 + [False])
        
        try:
            employee = Employee.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
                department=department,
                position=position,
                salary=salary,
                hire_date=hire_date,
                is_active=is_active
            )
            employees_created += 1
            print(f"Created: {employee.full_name} - {department} - {position}")
            
        except Exception as e:
            print(f"Error creating employee {first_name} {last_name}: {e}")
    
    print(f"\nSuccessfully created {employees_created} sample employees!")
    print("\nDepartment distribution:")
    for dept in departments:
        count = Employee.objects.filter(department=dept).count()
        print(f"  {dept}: {count} employees")
    
    print(f"\nTotal employees: {Employee.objects.count()}")
    print(f"Active employees: {Employee.objects.filter(is_active=True).count()}")
    print(f"Inactive employees: {Employee.objects.filter(is_active=False).count()}")

if __name__ == "__main__":
    create_sample_employees()
