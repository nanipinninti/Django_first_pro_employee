from django.urls import path
from . import view


urlpatterns = [
    path('<int:pk>/',view.employee_details,name="employee_details")
]