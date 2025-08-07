from django.shortcuts import render
from django.http import HttpRequest
from employees.models import Employee
def home(req):
    employees = Employee.objects.all()
    print(employees)
    context  = {
        'employees' : employees,
        'nani' : [1,2,3,4,5]
    }
    return render(req,'home.html',context)