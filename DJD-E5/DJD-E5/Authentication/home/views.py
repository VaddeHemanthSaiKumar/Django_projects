from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import To_do
# Create your views here.

@login_required(login_url="login")
def index(request):
    if request.method == "POST":
        task = request.POST.get('task')
        desc = request.POST.get('desc')
        To_do.objects.create(task = task , desc = desc ,user = request.user)
        print("added")
    return render(request,'index.html')

@login_required(login_url='login')
def display(request):
    data = To_do.objects.filter(user =request.user)
    context = {
        'data':data
    }
    return render(request,'display.html',context)
