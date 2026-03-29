from django.shortcuts import render , redirect
from .models import Student_Db

# Create your views here.
def index(request):
    if request.method == "POST":
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        dob = request.POST.get('DOB')
        qual = request.POST.get('qual')
        stream = request.POST.get('stream')
        gender = request.POST.get('gender')
        mail = request.POST.get('mail')
        # print(name,mobile,dob,qual,stream,gender,mail)
        Student_Db.objects.create(name =name,phone = mobile , dob = dob,qualification = qual,stream = stream , gender = gender,email = mail)
        print("data added successfully")
        return redirect('display')

    return render(request,'index.html')


def display(request):
    data = Student_Db.objects.all().order_by('-id')
    context = {'data':data}
    return render(request,'display.html',context)

def single(request,a):
    data = Student_Db.objects.get(id =a)
    context = {
        'data':data
    }
    return render(request,'single.html',context)

def edit(request,b):
    data = Student_Db.objects.get(id = b)
    if request.method == "POST":
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        dob = request.POST.get('DOB')
        qual = request.POST.get('qual')
        stream = request.POST.get('stream')
        gender = request.POST.get('gender')
        mail = request.POST.get('mail')
        data.name = name
        data.phone = mobile 
        data.dob = dob
        data.gender = gender
        data.qualification = qual
        data.email = mail 
        data.stream = stream
        data.save()
        return redirect('display')
    context = {
        'data':data,
        'var':True
    }
    return render(request,'update.html',context)


def delete(request,id):
    Student_Db.objects.get(id = id).delete()
    return redirect('display')
    