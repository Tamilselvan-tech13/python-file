#Electricity Consumption Category

a=int(input("Enter electricity units:"))

if a<=100:
    print("Low")
elif a<=300:
    print("Moderate")
elif a<=500:
    print("High")
else:
    print("Very High")


#Product Purchase Eligibility

a=int(input("Enter your age:"))
b=float(input("Enter monthly income:"))
c=float(input("Enter product price:"))

if a>=18 and b>=15000 and c<=b*0.5:
    print("Purchase Allowed")
else:
    print("Purchase Rejected")


#Number Checking

a=int(input("Enter a number:"))

if a>0:
    print("Positive")
elif a<0:
    print("Negative")
else:
    print("Zero")

if a%2==0:
    print("Even")
else:
    print("Odd")

if a%3==0 and a%5==0:
    print("Divisible by both 3 and 5")
else:
    print("Not divisible by both 3 and 5")


#Login System

username="admin"
password="1234"

for i in range(3):
    a=input("Enter username:")
    b=input("Enter password:")

    if a==username and b==password:
        print("Successful Login")
        break
    else:
        print("Incorrect username or password")

else:
    print("Account Locked")


#Unique Values Without Set

numbers=[10,20,10,30,20,40,50,30]
a=[]

for i in numbers:
    if i not in a:
        a.append(i)

print(a)


#Menu Driven Money Program

a={"balance":0,"history":[]}

def add_money():
    b=float(input("Enter amount:"))
    a["balance"]=a["balance"]+b
    a["history"].append("Added "+str(b))
    print("Money Added")

def spend_money():
    b=float(input("Enter amount:"))

    if b<=a["balance"]:
        a["balance"]=a["balance"]-b
        a["history"].append("Spent "+str(b))
        print("Money Spent")
    else:
        print("Insufficient Balance")

def check_balance():
    print("Balance:",a["balance"])

def transaction_history():
    for i in a["history"]:
        print(i)

while True:
    print("1. Add Money")
    print("2. Spend Money")
    print("3. Check Balance")
    print("4. Transaction History")
    print("5. Exit")

    b=int(input("Enter Choice:"))

    if b==1:
        add_money()
    elif b==2:
        spend_money()
    elif b==3:
        check_balance()
    elif b==4:
        transaction_history()
    elif b==5:
        print("Thank You")
        break
    else:
        print("Invalid Choice")


#Electricity Bill Calculation

a=int(input("Enter electricity units:"))

if a<=100:
    b=a*2
elif a<=200:
    b=a*3
elif a<=300:
    b=a*5
else:
    b=a*7

print("Electricity Bill:",b)


#Pattern Program

for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    for j in range(2*i-1):
        print("*",end=" ")
    print()