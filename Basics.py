# basics of .py
a = float(input("Enter the long")) #basic inp
b = int(input("Enter the value of var")) #type casted input
print("Normal print")
print(f"This is formated print can use dynamic values \n name is  = {a} \n b value is = {b}")
print(f"type of a = {type(a)}\n type of b = {type(b)}")#returning type of an var 
# type casting 
c = int(a)
d = str(b)
print(f"{c},{d}")
temp = input("Enter the input") #without the type cased inpt the input takes any value as the string even inpt is given 
print("temp1","temp2","temp3","this is the seperation technique using any elem",sep="-")
print("End methods in python",end="\n")


# isinstance methods checks if the variable in desired format or not 

print(isinstance(c,int))

# operators 
temp1  = 20
temp2 = 30
print(f"mutiply = {temp1*temp2} \n add = {temp1+temp2} \n sub = {temp1-temp2} \n div = {temp1/temp2} \n floor div = {temp1//temp2} \n mod = {temp1%temp2} \n exp = {temp1**temp2}")


# ternary operator py
c = 20
d = 40
print("c is greater {c}" if c > d else "d is greater {d}") 


