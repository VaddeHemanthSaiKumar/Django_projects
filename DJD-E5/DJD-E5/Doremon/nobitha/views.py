from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,'index.html')


def nobitha(request):
    return render(request,'nobitha.html')

def shizuka(request):
    return render(request,'shizuka.html')

def suneo(request):
    return render(request,'suneo.html')

def gian(request):
    return render(request,'gian.html')

def dekisugi(request):
    return render(request,'dekisugi.html')
    