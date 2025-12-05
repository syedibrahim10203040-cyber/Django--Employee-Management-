from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count, Avg, Sum, Min, Max
from django.utils import timezone
from datetime import datetime, timedelta
import json
from .models import Employee
from .forms import EmployeeForm


def employee_list(request):
    """Display list of all employees with search and pagination"""
    search_query = request.GET.get('search', '')
    employees = Employee.objects.all()
    
    if search_query:
        employees = employees.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(department__icontains=search_query) |
            Q(position__icontains=search_query)
        )
    
    paginator = Paginator(employees, 10)  # Show 10 employees per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'total_employees': employees.count()
    }
    return render(request, 'crud_app/employee_list.html', context)


def employee_detail(request, pk):
    """Display details of a specific employee"""
    employee = get_object_or_404(Employee, pk=pk)
    context = {
        'employee': employee
    }
    return render(request, 'crud_app/employee_detail.html', context)


def employee_create(request):
    """Create a new employee"""
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            employee = form.save()
            messages.success(request, f'Employee {employee.full_name} has been created successfully!')
            return redirect('employee_detail', pk=employee.pk)
    else:
        form = EmployeeForm()
    
    context = {
        'form': form,
        'title': 'Add New Employee'
    }
    return render(request, 'crud_app/employee_form.html', context)


def employee_update(request, pk):
    """Update an existing employee"""
    employee = get_object_or_404(Employee, pk=pk)
    
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            employee = form.save()
            messages.success(request, f'Employee {employee.full_name} has been updated successfully!')
            return redirect('employee_detail', pk=employee.pk)
    else:
        form = EmployeeForm(instance=employee)
    
    context = {
        'form': form,
        'employee': employee,
        'title': f'Update {employee.full_name}'
    }
    return render(request, 'crud_app/employee_form.html', context)


def employee_delete(request, pk):
    """Delete an employee"""
    employee = get_object_or_404(Employee, pk=pk)
    
    if request.method == 'POST':
        employee_name = employee.full_name
        employee.delete()
        messages.success(request, f'Employee {employee_name} has been deleted successfully!')
        return redirect('employee_list')
    
    context = {
        'employee': employee
    }
    return render(request, 'crud_app/employee_confirm_delete.html', context)


def home(request):
    """Enhanced home page with comprehensive dashboard statistics"""
    # Basic counts
    total_employees = Employee.objects.count()
    active_employees = Employee.objects.filter(is_active=True).count()
    inactive_employees = total_employees - active_employees
    recent_employees = Employee.objects.order_by('-created_at')[:5]
    
    # Department statistics
    department_stats = Employee.objects.values('department').annotate(
        count=Count('id')
    ).order_by('-count')[:6]
    
    # Salary statistics
    salary_stats = Employee.objects.aggregate(
        avg_salary=Avg('salary'),
        total_payroll=Sum('salary'),
        min_salary=Min('salary'),
        max_salary=Max('salary')
    )
    
    # Monthly hiring trends (last 6 months)
    six_months_ago = timezone.now() - timedelta(days=180)
    monthly_hires = Employee.objects.filter(
        hire_date__gte=six_months_ago
    ).extra(
        select={'month': "strftime('%%Y-%%m', hire_date)"}
    ).values('month').annotate(
        count=Count('id')
    ).order_by('month')
    
    # Recent activity (last 7 days)
    week_ago = timezone.now() - timedelta(days=7)
    recent_activity = Employee.objects.filter(
        created_at__gte=week_ago
    ).order_by('-created_at')[:10]
    
    # Position distribution
    position_stats = Employee.objects.values('position').annotate(
        count=Count('id')
    ).order_by('-count')[:5]
    
    # Prepare chart data for JavaScript
    department_chart_data = {
        'labels': [dept['department'] for dept in department_stats],
        'data': [dept['count'] for dept in department_stats]
    }
    
    position_chart_data = {
        'labels': [pos['position'] for pos in position_stats],
        'data': [pos['count'] for pos in position_stats]
    }
    
    monthly_chart_data = {
        'labels': [hire['month'] for hire in monthly_hires],
        'data': [hire['count'] for hire in monthly_hires]
    }
    
    # Calculate growth percentage (comparing last month vs current month)
    current_month = timezone.now().replace(day=1)
    last_month = (current_month - timedelta(days=1)).replace(day=1)
    
    current_month_hires = Employee.objects.filter(
        hire_date__gte=current_month
    ).count()
    
    last_month_hires = Employee.objects.filter(
        hire_date__gte=last_month,
        hire_date__lt=current_month
    ).count()
    
    growth_percentage = 0
    if last_month_hires > 0:
        growth_percentage = ((current_month_hires - last_month_hires) / last_month_hires) * 100
    
    context = {
        'total_employees': total_employees,
        'active_employees': active_employees,
        'inactive_employees': inactive_employees,
        'recent_employees': recent_employees,
        'department_stats': department_stats,
        'salary_stats': salary_stats,
        'recent_activity': recent_activity,
        'position_stats': position_stats,
        'growth_percentage': round(growth_percentage, 1),
        'current_month_hires': current_month_hires,
        'department_chart_data': json.dumps(department_chart_data),
        'position_chart_data': json.dumps(position_chart_data),
        'monthly_chart_data': json.dumps(monthly_chart_data),
    }
    return render(request, 'crud_app/home.html', context)
