from django.shortcuts import render, redirect
from .forms import AccountCreationForm , Recaptcha
from .models import Accounts
from django.core.mail import send_mail
from .utils.otp import otp
from django.conf import settings
from django.contrib import messages
# Create your views here.

def  index(request):
    return render(request,'index.html')


def acc_creation(request):
    form = AccountCreationForm()
    form1 = Recaptcha()
    if request.method == "POST":
        form = AccountCreationForm(request.POST,request.FILES)
        form1 = Recaptcha(request.POST)
        if form.is_valid() and form1.is_valid():
            form.save()
            print('added')
    context = {
        'form':form,
        'form1':form1
    }
    return render(request,"acc_creation.html",context)

def pin_gen(request):
    msg=""
    data=None
    if request.method=="POST":
        acc=int(request.POST.get('acc'))
        aadhar=int(request.POST.get('aadhar'))
        phone=int(request.POST.get('phone'))
        try:
            data=Accounts.objects.get(acc_num=acc)
        except:
            msg="Account doesn't Exist"
        
        if data:
            if data.aadhar==aadhar:
                if data.phone==phone:
                    b=otp()
                    send_mail(f"OTP is {b}","don't share your one time password with anyone and it will expire in 10mins",settings.EMAIL_HOST_USER,[data.email],fail_silently=True)
                    request.session['acc']=data.acc_num
                    request.session['opt']=b
                    return redirect('valid')
                else:
                    msg="phone number is not valid"
            else:
                msg="aadhar number mismatch"
    context={
        'msg':msg
    }
    return render(request,'pin_gen.html',context)

def validation(request):
    msg=""
    if request.method=="POST":
        opt=int(request.session['opt'])
        acc=int(request.session['acc'])
        otp=int(request.session['otp'])
        pin=int(request.session['pin'])
        c_pin=int(request.session['c_pin'])
        if otp==opt:
            if pin==c_pin:
                data=Accounts.objects.get(acc_num==acc)
                data.set_pin(str(pin))
                data.save()
                return redirect('home')
            else:
                msg="Pin missmatch"
        else:
            msg="OTP is invalid PLease Try again"
        #print(opt,acc)
    context={
        'msg':msg
    }
    return render(request,'valid.html',context)

def check_balance(request):
    msg=""
    data=None
    if request.method=="POST":
        acc=int(request.POST.get('acc'))
        pin=int(request.POST.get('pin'))
        try:
            data=Accounts.objects.get(acc_num=acc)
        except:
            msg='acc number is invalid'
        if data:
            d_pin=data.get_pin()
            print(d_pin,pin)
            if int(d_pin)==int(pin):
                msg=f"Your current Available Balance id {data.balance} ₹"
            else:
                msg='pin is incorrect'
    context={
        'msg':msg
    }
    return render(request,'check.html',context)   
            
def deposit(request):
    data=None
    if request.method=='POST':
        acc=request.POST.get('acc')
        pin=request.POST.get('pin')
        amt=int(request.POST.get('amt'))
        try:
            data=Accounts.objects.get(acc_num=acc)
        except:
            messages.error(request,'account not found','transaction.html')
        if data:
            if int(data.get_pin())==int(pin):
                if amt>=100:
                    if amt<=10000:
                        old_bal=data.balance
                        data.balance=old_bal+amt
                        data.save()
                        return redirect('home')
                    else:
                        messages.error(request,'amount is high so please contact the branch','transaction.html')
                else:
                    messages.error(request,'amount is too low','transaction.html')
            else:
                messages.error(request,'invalid pin','transaction.html')
    return render(request,'transaction.html')

def withdrawal(request):
    data=None
    if request.method=='POST':
        acc=request.POST.get('acc')
        pin=request.POST.get('pin')
        amt=int(request.POST.get('amt'))
        try:
            data=Accounts.objects.get(acc_num=acc)
        except:
            messages.error(request,'account not found','transaction.html')
        if data:
            if int(data.get_pin())==int(pin):
                if amt>=100:
                    if amt<=10000:
                        old_bal=data.balance
                        if old_bal>=amt:
                            data.balance=old_bal-amt
                            data.save()
                            return redirect('home')
                        else:
                            messages.error(request,'insufficient balance','transaction.html')
                    else:
                        messages.error(request,'amount is high so please contact the branch','transaction.html')
                else:
                    messages.error(request,'amount is too low','transaction.html')
            else:
                messages.error(request,'invalid pin','transaction.html')
    return render(request,'transaction.html')

def acc_transfer(request):
    data=None
    if request.method=='POST':
        f_acc=request.POST.get('f_acc')
        t_acc=request.POST.get('t_acc')
        pin=request.POST.get('pin')
        amt=int(request.POST.get('amt'))
        try:
            data=Accounts.objects.get(acc_num=f_acc)
        except:
            messages.error(request,'account not found','acc_transfer.html')
        if data:
            if int(data.get_pin())==int(pin):
                if amt>=1:
                    if amt<=10000:
                        old_bal=data.balance
                        if old_bal>=amt:
                            data.balance=old_bal-amt
                            data.save()
                            try:
                                data1=Accounts.objects.get(acc_num=t_acc)
                            except:
                                messages.error(request,'account not found','acc_transfer.html')
                            if data1:
                                old_bal1=data1.balance
                                data1.balance=old_bal1+amt
                                data1.save()
                                return redirect('home')
                        else:
                            messages.error(request,'insufficient balance','acc_transfer.html')
                    else:
                        messages.error(request,'amount is high so please contact the branch','acc_transfer.html')
                else:
                    messages.error(request,'amount is too low','acc_transfer.html')
            else:
                messages.error(request,'invalid pin','acc_transfer.html')