from django.contrib.auth.models import AbstractUser
from django.db import models


class Customer(AbstractUser):
    phone_number = models.CharField(max_length=15,unique=True,null=True,blank=True)

    def __str__(self):
        return self.username



class Enquiery(models.Model):
    First_Name = models.CharField(max_length=50,unique=True,null=True,blank=True)
    Last_Name =models.CharField(max_length=50,unique=True,null=True,blank=True)
    Phone_Number = models.CharField(max_length=50,unique=True,null=True,blank=True)
    Service_Required = models.CharField(max_length=50,unique=True,null=True,blank=True)
    Email = models.EmailField(max_length=50,unique=True,null=True,blank=True)
    Messages = models.CharField(max_length=50,unique=True,null=True,blank=True)

    def __str__(self):
        return self.First_Name