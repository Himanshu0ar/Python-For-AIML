"""Two approaches to written code in python:
1. Procedural Programming --> using functions
2. Object Oriented programming --> using objects(Real Entities) / Methods
"""

"""Railway Form ----> Class[Templates/Blueprint]
   info form of Himanshu ----> Object[Entity]
   info form of Shriji ----> Object[Entity]
   info form of Radhe  ----->Object[Entity]
   info form of Ladali ----> Object[Entity]
"""
#One of the key feature of oop is incapsulation which means internal states of object is hidden and can only be modify or access through object's methods. 


# self --> self ka mtlb wo object(a) jiske liye ye method(a.info) call kiya ja rha hai  ---> yha self ka mtlb (a) hai
#Example
"""class Person:
    name = "Himanshu"
    occupation = "Student"
    networth = 0.0

    def info(self):
        print(f"{self.name} is a {self.occupation}")

a = Person()
b = Person()   #they are different object havind different info.
c = Person()

a.name = "Shriji"
a.occupation = "Ladali Sarkar"

b.name = "Radhe"
b.occupation = "Love"

c.name = "Ladali"
c.occupation = "Devi"

#print(a.name)

a.info()
b.info()
c.info()"""


#Constructor ---> it is a unique function that get called automatically when an object is created of a class. 
            # the main purpose of constructor is to assign values to the data members of the class. It can not return any value other than NONE.
# Constructor are of two types: 1.Parameterized Constructor(self,name,goal)   2.Default Contructor(self)

"""class Bhagwan:
    def __init__(self,name,goal):  #Constructor
        self.name = name
        self.goal = goal

    def info(self):
        print(f"{self.name} has a goal of {self.goal}.")

a = Bhagwan("Radhe","Love")
b = Bhagwan("Krishna","Love")   

a.info()
b.info() """ 

#Decorator : it is a function that takes another functions as an arguement and return a new function that modifies the behavior of original function. the new function is always reffered as a decorated.
"""def greet(fx):
    def mfx(*args , **kwargs):
        print("Good Morning")
        fx(*args , **kwargs)
        print("Thanks for using this function.")
    return mfx

@greet
def hello():
    print("Hello!")
def add(a,b):
    print(a+b)

hello()
greet(add)(1,2)"""





#**********************BY CHAI AND CODE ***************************************************************************************************************************************************************
class Car:      
    total_car = 0
                                                 #class
    def __init__(self, brand, model, ):                        #functions
        self.__brand = brand                                   #Attributes or Variables
        self.model = model
        Car.total_car += 1

    def get_brand(self):                                     #Getter Method --> to get private data
        return self.__brand

    def fullName(self):
        return f"{self.brand} {self.model}"
    
    def fuleType(self):
        return "Patrol Or Disel"

class ElectricCar(Car):
    def __init__(self, brand , model , battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    def fuleType(self):
        return "Electric Charge"

my_tesla = ElectricCar("Tesla", "Model S", "85kWH")
#print(my_tesla.fuleType())


my_car = Car("Toyota", "Innova Crysta")
#print(my_car.__brand)
print(my_car.get_brand())
# print(my_car.model)
#print(my_car.fuleType())

myNewCar = Car("Tata", "Safari")
# print(myNewCar.brand)

print(Car.total_car)

 
 