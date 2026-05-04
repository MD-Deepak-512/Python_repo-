# basics function activity 
def PercentageCalc(Total,part):
    temp = (part/Total)*100
    return temp

total = int(input("Enter the totla "))
Part = int(input("Enter the Part "))
Percentage  = PercentageCalc(total,Part)
print(f"This is your percentage : {Percentage}")
