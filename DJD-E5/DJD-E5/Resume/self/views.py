from django.shortcuts import render , HttpResponse

# Create your views here.
def index(request):
    # return HttpResponse("my name is sagar , <br> i'm 16 years old ")
    return render(request,'self_intro.html')