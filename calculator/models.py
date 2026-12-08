from django.db import models

# Create your models here.
class Calculate(models.Model):
    num1=models.IntegerField()
    
    num2=models.IntegerField()   

    result=models.IntegerField() 