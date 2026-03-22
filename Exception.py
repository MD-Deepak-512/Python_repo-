#exception handling in py
try:
    i = input("enter an value")
    b = int(i)
    temp  = 1
    cont = i+temp
except ValueError:
    print(f"Exception occuring due to invalid type ")


try:
    num = int(input("Enter an num"))
    total = 100/num
except ZeroDivisionError:
    print(f"This is number is not divisible by zero {num}")
else:
    print(total)
finally:
    print(" - - - - - - - - Execution ended - - - - - - - -")



try:
    temp1 = input("enter an number if not follows the exception")
    total2 = 100/temp1
except Exception as e:
    print(f"exception occured{e}")


# Exception raising 
