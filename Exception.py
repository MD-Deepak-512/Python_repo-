# #exception handling in py
# try:
#     i = input("enter an value")
#     b = int(i)
#     temp  = 1
#     cont = i+temp
# except ValueError:
#     print(f"Exception occuring due to invalid type ")


# try:
#     num = int(input("Enter an num"))
#     total = 100/num
# except ZeroDivisionError:
#     print(f"This is number is not divisible by zero {num}")
# else:
#     print(total)
# finally:
#     print(" - - - - - - - - Execution ended - - - - - - - -")



# try:
#     temp1 = input("enter an number if not follows the exception")
#     total2 = 100/temp1
# except Exception as e:
#     print(f"exception occured{e}")


# # Exception raising 
# class InsufficientFunds(Exception):
#     def __init__(self,balance,amount):
#         self.amount = amount
#         self.balance = balance
#         super().__init__(f"Need {amount},only have {balance}")

# def withdraw(balance,amount):
#     if amount>balance:
#         raise InsufficientFunds(balance,amount)
#     return balance-amount

# try:
#     withdraw(100,260)
# except Exception as e:
#     print(f"This is the execption occured {e}")



class AgeError(Exception):
    def __init__(self,age):
        self.age = age
        if(age>20):
            super().__init__(f"This is ur age {age},so you can vote")
        else:
            super().__init__(f"Your not eligible as you {age}")

try:
    ag = int(input("Enter the age"))
    if(ag>20):
        raise AgeError(ag)
except AgeError as e:
    print(f"Error {e}")

