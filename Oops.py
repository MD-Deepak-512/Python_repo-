print("oops basics in py")
class Car:
    def __init__(self,name,brand):
        self.name = name 
        self.brand = brand
        
    def display(self):
        print("the name of the car is ",self.name)
        print("the brand of the car is ",self.brand)

car1 = Car("mustang","ford") #object creation 
car1.display()



#inheritance in python

class Animal:
    def __init__(self,name,sound):
        self.name = name 
        self.sound = sound
    def specs(self):
        return f"This is the specs of the dog \n ===>{self.name} \n ===> {self.sound}"

class Dog(Animal):
    def __init__(self,name,Breed):
        super().__init__(name,"woof")  #calling all the functions into this class and using it in this
        self.Breed  = Breed
    def breed(self):
        return f"This is the breed of the dog {self.Breed}"
    

Dog1 = Dog("Lucy","German")
print(Dog1.specs())
print(Dog1.breed())



# polymorphism in python 

class Shape:
    def __init__(self,name):
        self.name = name
    def area(self):
        return 5*10

class Triangle(Shape):
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return 3.14*self.radius*self.radius

class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        return self.length*self.breadth

rectangle = Rectangle(20,30)
trianlge  = Triangle(10)

print(rectangle.area())
print(trianlge.area())




#another methods of over riding without any in heritance 

class Duck:
    def sound(self): return f"Quake!!!!"

class Hen:
    def sound(self): return f"ko ko"

def make_it_sound(obj):
    print(obj.sound())

make_it_sound(Hen())
make_it_sound(Duck())

