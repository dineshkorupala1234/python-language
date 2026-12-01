# Advanced oop covers python features for desgining flexible class hirearchies and controlling how the projects will behave 

# ABSTRACT BASE CLASS
''' It is just like a blueprint class , here we cant create objects directly 
  > It helps in stopping the creation of incomplte class
  > And it is used to desgin polymorphism cleanly   
'''
from abc import ABC , abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
class square:
     def __init__(self,side):
        self.side=side
     def area(self):
            return self.side*self.side
print(square(4).area())

# MRO - (METHOD RESOLUTION ORDER )
# When a method or attribute is called,  it tells that in which order the python is searching class that path is called MRO 
# Mainly it is important in multiple inheritance , like if there is same method name in 2nd parent class also the MRO decides that which should be run first 
class A:
    def greet (self):
        print(" Hello from A ")
class B:
    pass
class C(A):
    pass
class D(B,C):
    pass
print([cls.__name__ for cls in D.mro()])        
D().greet()

# DESCRIPTORS
# Python lo oka class attribute read chesnapudu , value assign chesapudu or delete chesnapudu , em jaragaalo customize chesey sepcial objects 
# Python lo use chesey @property , @static method , @class method venuka pani chesey main enginee ye E descriptors 

class Age :
    def __get__(self,person,owner):
        if person is None:
            return self
    def __set__(self,person,value):
        if value <0:
            raise ValueError("Age canbt be negative")
        person._age=value
class person:
    age = Age()  
person=person()
person.age =22
print(person.age)

# META CLASSES : Metaclass is the class of a class, it controlls how classes are created
