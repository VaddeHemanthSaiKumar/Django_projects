from django.shortcuts import render

# Create your views here.
def mxhome(request):
    return render(request,'mxhome.html')


def new(request):
    return render(request,'new.html')
    