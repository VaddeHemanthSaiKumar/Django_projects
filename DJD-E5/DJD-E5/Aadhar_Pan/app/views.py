from django.shortcuts import render
from .forms import UserForm
# Create your views here.
def index(request):
    form = UserForm()
    if request.method == "POST":
        form = UserForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            print("saved")
    context = {'form':form}
    return render(request,'index.html',context)

