from django.shortcuts import render

students = [
    {'name':'friya',"phone":9876543210,"mail":'dadslittleprinces123@gmail.com','clg':'Mastan University','stream':'CSE','branch':'CSM',"gen":"female","per":"98%","yop":2025,"dob":"01-01-0001",'address':'mental hospital','attenance':68},
    
    {'name':'deeekshitha',"phone":7876543210,"mail":'attitudegirl111@gmail.com','clg':'Matha sri University','stream':'ECE','branch':'ECE',"gen":"female","per":"75%","yop":2025,"dob":"10-02-1948",'address':'mental hospital phase 2','attenance':65},
    {'name':'manohar',"phone":"0020701234","mail":'chimtu_model_143@gmail.com','clg':'bhAAi University','stream':'MSC','branch':'CS',"gen":"male","per":"55%","yop":2028,"dob":"10-02-1967",'address':'JNTU','attenance':35},
]

# Create your views here.
def student(request):
    name = "sagar"
    age = 16
    dob = "16-07-2010"
    yop = 2030
    context = {
        'name' : name,
        'age' :age,
        'dob':dob,
        'yop': yop,
        'data':students
    }
    return render(request,'index.html',context)


emp = [
    {'name':'manohar','id':'007','dob':'01-01-1999','doj':'20-02-2026','address':'erragadda','blood':'b-ve','role':'Associate Software Developer','sal':350000,'gender':'female'},
    {'name':'manohar','id':'007','dob':'01-01-1999','doj':'20-02-2026','address':'erragadda','blood':'b-ve','role':'Associate Software Developer','sal':350000,'gender':'male'},
    {'name':'manohar','id':'007','dob':'01-01-1999','doj':'20-02-2026','address':'erragadda','blood':'b-ve','role':'Associate Software Developer','sal':350000,'gender':'female'},
    {'name':'manohar','id':'007','dob':'01-01-1999','doj':'20-02-2026','address':'erragadda','blood':'b-ve','role':'Associate Software Developer','sal':350000,'gender':'male'},
]

def employee(request):
    context = {
        'company':"Google",
        'data':emp
    }
    return render(request,'employee.html',context)
