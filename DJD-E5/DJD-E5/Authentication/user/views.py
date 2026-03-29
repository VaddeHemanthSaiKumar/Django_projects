from django.shortcuts import render , redirect
from .forms import RegistrationForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login,logout
# Create your views here.

def register(request):
    form = RegistrationForm()
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            # print("added")
            return redirect("login")
    context = {'form':form}

    return render(request,'register.html',context)

def log_in(request):
    msg = ""
    if request.method == "POST":
        un = request.POST.get('un')
        pswd = request.POST.get('pswd')
        # print(un ,pswd)
        try:
            a = User.objects.get(username = un)
        except Exception as e:
            msg = e
        if a:
            user = authenticate(request,username = un , password = pswd)
            print(user)
            login(request,user)
            return redirect('home')
    context = {'msg':msg}
    return render(request,'login.html',context)


def log_out(request):
    logout(request)
    return redirect("login")