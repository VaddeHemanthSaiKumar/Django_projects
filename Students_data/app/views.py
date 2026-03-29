from django.shortcuts import render, redirect
from .models import Student_Db

# Create your views here.
def index(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        dob = request.POST.get('dob')
        qual = request.POST.get('qual')
        stream = request.POST.get('stream')
        gender=request.POST.get('gender')
        mail = request.POST.get('mail')

        Student_Db.objects.create(name=name, email=mail, phone=mobile, dob=dob, qualification=qual, stream=stream, gender=gender)
        print('Data added successfully')
        return redirect('display')
    
    return render(request, 'index.html')

def display(request):
    data = Student_Db.objects.all().order_by('-id')
    context = {'data': data}
    return render(request, 'display.html', context)

def single(request, id):
    student = Student_Db.objects.get(id=id)
    context = {'data': student}
    return render(request, 'single.html', context)

def update(request,b):
    data=Student_Db.objects.get(id=b)
    if request.method=='POST':
        name=request.POST.get('name')
        mobile=request.POST.get('mobile')
        dob=request.POST.get('dob')
        qual=request.POST.get('qual')
        stream=request.POST.get('stream')
        gender=request.POST.get('gender')
        mail=request.POST.get('mail')
        data.name=name
        data.email=mail
        data.phone=mobile
        data.dob=dob
        data.qualification=qual
        data.stream=stream
        data.gender=gender
        data.save()
        return redirect('display')
    context={'data':data,'var':True}
    return render(request,'update.html',context)


def delete(request, id):
    data = Student_Db.objects.get(id=id)
    data.delete()
    return redirect('display')