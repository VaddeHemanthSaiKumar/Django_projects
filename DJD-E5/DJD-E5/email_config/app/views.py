from django.shortcuts import render , HttpResponse
from django.conf import settings
from django.core.mail import send_mail
# Create your views here.
def index(request):
    if request.method == "POST":
        name  = request.POST.get('name')
        mail  = request.POST.get('mail')
        text  = request.POST.get('text')
        # print(name , mail,text)
        send_mail("thanks for ur query","our team will contact u in 24 hrs",settings.EMAIL_HOST_USER,[mail],fail_silently=True)
        return HttpResponse("sent")
    return render(request,'index.html')
