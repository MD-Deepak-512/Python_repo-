#List data structure in py 
#types of list and creation of list

List = [1,2,3,4,5] #list of int

list2 = ["a","b","c","d"] #list of str

list4= [[1,2],[3,4],[5,6],[7,8]] #nested list 

name  = "Deepak"
list3 = list(name) #converts string into an list 
print(f"{list3}")
print(list4[1][1]) #Nested list access



#list built in functions
List.append(10)
List.pop()
List.insert(2,100);
List.remove(2) #removes the first occurence of the element

List.extend([10,11,12])
List.sort()
List.count(10)
x = len(List)
print(f"Lenght of the list ==> {x}")
print(List)

L2 = List.copy()
print(f"this is the copied list {L2} ")
print(f"slicing of the list arr[start:stop:step] ==> {List[0:3:1]}")

#list Built in functions 

print(f"Lenght of array using the len() ==> {len(List)}")
print(f"Min of array using the min() ==> {min(List)}")
print(f"Max of array using the max() ==> {max(List)}")
print(f"sorted of array using the sorted() ==> {sorted(List)}")
print(f"sum of all  array elemnts using the sum() ==> {sum(List)}")

print(f"Reversed version of the list using reverse(arr) ==> {List.reverse()}")

List.clear()


L1 = [1,2,3,4,5,6,7,]
L1.remove(4)
print(L1)
