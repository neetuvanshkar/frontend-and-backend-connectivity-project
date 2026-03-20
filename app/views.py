from django.shortcuts import render
from .models import User
# Create your views here.

def form_page(request):
    return render(request, "form.html")

def form_submit(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        print(name, email)
        User.objects.create(name=name, email=email)
        return render(request,'success.html',{'name':name}, status=201)
        

