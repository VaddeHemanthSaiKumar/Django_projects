import sqlite3
connect = sqlite3.connect("Bank.db")
cursor = connect.cursor()
from functions import acc_creation , set_pin , check_balance , deposit ,withdraw , acc_transfer

# cursor.execute("create table Accounts (name varchar(32) not null , acc_num number(11) primary key ,gender varchar(6) not null ,mobile number(10) unique ,  aadhar number(12) unique ,address varchar(200) not null , mail varchar(50) not null , dob date not null , acc_type varchar(30) not null ,  nomine varchar(32), bal number default(1000) , pin default('0000') );")
# print("table created successfully ")

# adding data to the table 

# cursor.execute("insert into Accounts (name,acc_num,gender,mobile,aadhar,address,mail,dob,acc_type,nomine) values('sendhil',9876543211,'male',8548286275,933288755428,'kphb colony','katraj657@gmail.com','14-02-2000','saving account','None'); ")
# connect.commit()


while True:
    print("*"*10,"welcome to PUNCH Bank","*"*10)
    op = int(input("SELECT THE BELOW OPTION \n1) Acc Creation \n2)Set Pin \n3)Check Balance \n4)Deposit \n5)Withdraw \n6)Account Transfer \n"))
    if op == 1:
        name = input("mi peru chapachu kadhaaa ... ")
        a = int(input("Sir Miru Madam\n1)Yes\n2)No "))
        if a == 1:
            gender = 'Female'
        elif a == 2:
            gender = "Male"
        else:
            gender = "others"
        mobile = int(input("number estey break esta .. "))
        aadhar = int(input("bus free aa"))
        address = input("address pettuuu.... ")
        mail = input("we will get back to u ...📧")
        dob = input("first cried on  ")
        b = int(input("1) Savings Account\n2)Current Account\n3)Joint Account"))
        if b == 1:
            acc_type = "Savings Account"
        elif b == 2:
            acc_type = "Current Account"
        else:
            acc_type = "Joint Account"
        nomine_name = input("who is responsible  andi  ")
        acc_creation(name,gender,mobile,aadhar,address,mail,dob,acc_type,nomine_name)
    elif op == 2:
        acc = int(input("enter the account number : "))
        mobile = int(input("enter the registered mobile number : ")) 
        aadhar = int(input("enter ur aadhar number : "))   
        set_pin(acc,mobile,aadhar)

    elif op == 3:
        acc = int(input("enter the Account Number : "))
        pin = int(input("enter the pin : "))
        check_balance(acc,pin)
    
    elif op == 4:
        acc = int(input("enter the Account Number : "))
        pin = int(input("enter the pin : "))
        deposit(acc,pin)

    elif op == 5:
        acc = int(input("enter the Account Number : "))
        pin = int(input("enter the pin : "))
        withdraw(acc,pin)

    elif op == 6:
        from_acc = int(input("enter the sender's acc number : "))
        to_acc = int(input("enter the receiver's acc number : "))
        pin = int(input("enter the pin"))
        acc_transfer(from_acc,to_acc,pin)
    else:
        exit()