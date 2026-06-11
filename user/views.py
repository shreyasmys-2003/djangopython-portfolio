from django.shortcuts import render,redirect
from .models import details
from django.contrib import messages
from django.core.mail import send_mail


# Create your views here.

def portfolio(request):
    return render(request,'portfolio.html')

def userdetails(request):
    if request.method=='POST':
        queries=details()
        queries.name=request.POST['name']
        queries.contact_no=request.POST['number']
        queries.email=request.POST['email']
        queries.message=request.POST['description']
        if request.POST['email']:
            send_mail(
                subject="Thank you for contacting us",
                message=f"""
                        Thanks for visiting our Portfolio {request.POST['name']}
                        we have received your mail and we will reply as soon as possible
                        
                        Have a Great Day
                              - Regards Shreyas J""",

                from_email="mailtoshreyasjmysuru@gmail.com",
                recipient_list=[request.POST['email']],
                fail_silently=True
            )
            send_mail(
                subject="New Portfolio Contact",
                message=f"""New Message From Your Portfolio :
                            name : {request.POST['name']}
                            email : {request.POST['email']}
                            contact : {request.POST['number']} 
                            
                            message: {request.POST['description']}""",
                from_email="mailtoshreyasjmysuru@gmail.com",
                recipient_list=["mailtoshreyasjmysuru@gmail.com"],
                fail_silently=False
            )
        queries.save()
        messages.success(request,'mail send successfully')
    return redirect('portfolio')