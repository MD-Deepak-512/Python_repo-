# String working and handling of string 

str  = str(input("Enter an string for manipulation: "))

print(f"String length using len() function:{len(str)}\n printing String letter using index string_name[index] methods  \n postive number means from start and negative means from last =  \n {str[0]} <= first element \n {str[-1]} <= last element \n \n  ")

print(f"String slicing  str_name[start_index:end_index]= {str[0:4]} \n if nothing is provided then it in end index then it fully prints from start index eg str[2:] = {str[2:]} \n similarly opposite of end index = {str[:5]} \n \n")

print(f" \n \n Basic string functions \n Uppercase = {str.upper()}\n Lower case = {str.lower()} \n capitalize ={str.capitalize()},\n case swapping upper<->lower =  {str.swapcase()}")

str1 = "This is white space checking string  "
print(f"String white space management => \n \t Removes the leading white space = {str1.strip()} \n \t replacing comp in str = {str1.replace(" ","-")}")

# counting and finding a string in a string 

str2 = "this is these string used for testing and hidden word is FindMe"
print(str2.count("e"))
print(str2.find("FindMe"))
print(str2.startswith("t")) #returns true if the str starting with 't'
print(str2.endswith("t")) #returns true if the str Ending\with 't'
print(str2.strip().split(","))

#string formating types how many ways can string be formated\
name = 'deepak'
age = 20.903575
print(f"Name = > {name} \n age: {age:.2f}") #2f prints only 2 decimal points and excepts after that
print("Name = > {}  \n age=> {:.2f}".format(name,age))
print("Name = > %s \n age => %.2f"%(name,age))


#combining words using join methods from an array
arr = ['my','Name', "is",'dash','enter']
print("-".join(arr))

#checking wheather the vars are number or alpha numeric values or just alphabets 

str3  = 'Deepak'
str4  = 'Deepak2'
str5  = '2024'
print(str3.isalpha())
print(str4.isalnum())
print(str5.isdigit())
print(str3.isupper())
print(str3.islower())
