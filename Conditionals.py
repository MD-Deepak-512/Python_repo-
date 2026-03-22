a = 10
b = 20

# basic conditionals 
if(a>b):
    print(f"{a} is greater than {b}")
elif(a==b):
    print(f"{a} is equals to  {b}")
else:
    print(f"{a} is smaller than {b}")

# ternary operator in python cls
marks = int(input('enter the maximum marks'))
optained_marks = int(input("enter the marks obtained by you"))
temp = int(input("Enter 1 to percentage and 0 to marks finding"))
print(f"{int(optained_marks/marks*100)} is percentage" if temp else f"marks=> {optained_marks}")



# nested if and if else
age = 20
salary = 1000
if(age>10):
    if(salary>=1000):
        print("Your eliglbe")
    else:
        print("your salary is not eligible")
else:
    print("your smaller")

# python swithc statement 

msg = 'start'
match msg:
    case "start":
        print("starting....")
    case "stop":
        print("stoping....")
    case "run":
        print("running....")