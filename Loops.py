temp1 = 10
for i in range(1,20,2):
    print(i)


arr= [] 
for i in range(40):
    arr.append(i)
for i in arr:
    print(arr[i],end='-')


# using for loop to print charecter of a string
str  = "Python prog"
for i in str:
    print(i,end=".")

# while loops this loops runs as long as the given condition is true if the condition is false then stops 
n = 5
times =1
while(n<10):
    print(f"while executed {times}")
    times+=1
    n+=1

# using break and continue statements 
# breaks breaks the loop

# continue skips the one cycle of an loops

while(True):
    temp = int(input("Enter an postive num"))
    if temp>0:
        break

for i in range(10):
    if i%2==0:
        continue
    print(i)



# mediocre loops concepts 
# enumerate 
lst1 = ["go",'live','ms']
fruits  = ['fru1','fru2','fru3','fru4']

for i, fruit in enumerate(fruits): #returns both the index and value from an arr
    print(f"{i}:{fruit}")


for lst1,fruits in zip(fruits,lst1): #combines two arrays and run simutaniously 
    print(f"{fruits} =  {lst1}")


for fruit in reversed(fruits): #loops backward
    print(f"{fruit}")
