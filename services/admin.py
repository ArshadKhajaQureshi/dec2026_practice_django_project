from django.contrib import admin

# Register your models here.
from services.models import Service
# imported our Service class from models.py file which we created


#created serviceadmin class (any name can be given)
class Serviceadmin(admin.ModelAdmin):   
    list_display=("service_icon", "service_title", "service_des")
#we craeted 3 fileds and that we kept in this list display(whatever we want to show in the admin panel)    

admin.site.register(Service, Serviceadmin)
# registered the models with the admin
#if this register command is not given then above admin display will not be shown in the admin panel
