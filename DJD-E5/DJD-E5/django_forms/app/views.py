from django.shortcuts import render
from .forms import ScholarShipForm
# Create your views here.
def index(request):
    form = ScholarShipForm()
    if request.method =="POST":
        form = ScholarShipForm(request.POST)
        if form.is_valid():
            form.save()
            print("saved")
    # print(form)
    context = {
        'form':form 
    }
    return render(request,'index.html',context)

