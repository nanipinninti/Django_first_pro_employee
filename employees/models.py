from django.db import models

# Create your models here.
class Employee(models.Model):
    firstName = models.CharField(max_length=100)
    lastName = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='images')
    email_address = models.EmailField(max_length=100,unique=100)
    phone_number = models.CharField(max_length=10,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now= True)

    def __str__(self):
        return self.firstName + " " + self.lastName
