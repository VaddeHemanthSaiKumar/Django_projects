from django.shortcuts import render,HttpResponse
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.
def index(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        query = request.POST.get('query')
        # print(f"Name: {name}, Email: {email}, Query: {query}")
        send_mail('thanks for your query',f'Hi {name},\n,{query}\nThank you for reaching out to us. We have received your query and will get back to you shortly.',settings.EMAIL_HOST_USER,[email],fail_silently=True)
        return HttpResponse('Query submitted successfully!')
    return render(request, 'index.html')