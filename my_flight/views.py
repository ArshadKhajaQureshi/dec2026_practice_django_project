from django.http import HttpResponse , JsonResponse
from django.shortcuts import render, redirect
from calculator.forms import userForm
from services.models import Service
from api.models import Student
from api.serializers import StudentSerializer
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser

def myaboutus(request):
    servicesData3=Service.objects.create(service_icon="JavaScript", service_title="The JavaScript frontend web" , service_des="the uses and applications")
    servicesData = Service.objects.all()
    #taking a variable servicesdata to get data from models via objects and using the fn all
    data={
        "servicesData" : servicesData
    }
    
    return render(request, "aboutus.html", data)

def contactus(request):
    servicesData1=Service.objects.filter(service_title="PHP").first()

    data={
        "servicesData" : servicesData1
    }
    
    return render(request, "contactus.html", data)

def myforms(request): 
    data={
        "title": "FlightPage",
        "mydata": "Flight_timings"
    }
    return render(request, "forms.html", data)    

# def calculator(request):
#     fn=userForm()
#     data1={'form':fn}
#     try:
#         # n1=request.GET['num1']
#         # n2=request.GET['num2']
#         if (request.method == "POST"):
#             n1=request.POST.get('num1')
#             n2=request.POST.get('num2')
#             print(n1,n2)  
#             n1 = int(n1)
#             n2 = int(n2)
#             addition1=n1+n2
#             data1={
#                 "addition1":addition1,
#                 'form':fn
              
#             }
#             print(addition1)
#             url = f"/checkbox/?addition={addition1}"

#             return redirect(url)
            
#     except:
#         pass 


#     return render(request, "calculate.html", data1)    

def django_template(request):
    addition1=request.GET.get('addition')
    data1={
        'cdata':'new paragraph',
        'title':'Home new',
        'bdata':'newbody',
        'clist':['php',"java","Django"],
        'addition1': addition1
    }
    return render(request, "checkbox.html", data1)


    
def calculator(request):
    fn=userForm()
    try:
#suppose user enters: num1=10 , num2=20, clicks the send button the browser sends these values to
# Django using a POST request. request.POST  contains the submitted information       
        if (request.method == "POST"):
            fn = userForm(request.POST)
            if fn.is_valid():
                obj = fn.save(commit=False)         # we create obj = Calculate(num1=10, num2=20)
                obj.result = obj.num1 + obj.num2    # Calculate result
                obj.save()

            
          
            addition1= obj.result

            print(addition1)
            url = f"/checkbox/?addition={addition1}"

            return redirect(url)
            
    except:
        pass 


    return render(request, "calculate.html", {'form':fn})    

@csrf_exempt
def student_api(request):
    if request.method =="GET":
            stu=Student.objects.all() #django model object
            print(stu)
            print("The type of stu fetched from db is ", type(stu))
            serializer=StudentSerializer(stu, many=True)
            return JsonResponse(serializer.data , safe=False)


    if request.method =="POST":
        data= JSONParser().parse(request)
#JSOnParser converst JSon request body---> python dictionary  
        serializer=StudentSerializer(data=data)      
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data )
        return JsonResponse(serializer.errors, status=400 )