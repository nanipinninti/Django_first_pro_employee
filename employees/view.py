from django.shortcuts import render,get_object_or_404
from .models import Employee
from django.http import Http404,HttpResponse



# Create your views here.
def employee_details(req,pk):
    # try:
    #     employee = Employee.objects.get(pk=pk)
    #     context = {
    #         'employees' : employee
    #     }
    #     # return render(req,'home.html',context)
    #     return HttpResponse(employee)
    # except:
    #     raise Http404
    employee = get_object_or_404(Employee,pk=pk)
    context = {
        "employee" : employee
    }
    return render(req,'employee.html',context)