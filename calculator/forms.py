from django import forms
from .models import Calculate

class userForm(forms.ModelForm):  

    class Meta: 
        model= Calculate
        fields=['num1', 'num2']
        
        
        
        
#meta is inner class, it provides configuration informatn to Django and which model
#  the form is asssociated. you do not need to manually create the num1 and num2 form fields

# Django automatically
# identifies the num1 field in the model
# identifies the num1 field in the model
# generating the corresponding form fields
# applying appropriate validation
# converting valid input into python integers

