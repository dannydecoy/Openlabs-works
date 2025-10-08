# Abstraction: a concept in programming that allows 
# you to show only the necessary information by 
# hiding the internal implementation details.

# A way to basically expose only the important
# features of an object / a system while concealing 
# the underlying complexity.


# To create an abstract class/method , you need to 
# import a module into your code base.


# These modules are basically files containing 
# (functions, classes and variables ) that are 
# logically grouped together too help organise and
# reuse code

# There are basically three types of modules:
# a. Inbuilt modules. E.g math, random and abc
# b. Standard library modules: E.g os, xml, urllib
# c. Third party modules: E.g numpy, pandas



from abc import ABC, abstractmethod
# from - used to import specific modules into your code
# abc - built in module that provides abstract classes and methods
# ABC - a class in the abc module that serves as the base for all abstract classes
# import - used to bring te imported modules into the 
# current namespace
# abstractmethod- a decorator used to declare a 
# method as abstract, meaning it must be implemented 
# by creating a concrete subclass. 





class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


    @abstractmethod
    def perimeter(self):
        pass




#Define concrete class for Rectangle
class Rectangle(Shape):
    def __init__(self, width, length):
        self.width= width
        self.length= length


    
    def area(self):
        return self.width * self.length




    def perimeter(self):
        return 2*(self.width + self.length)

    


def main():
    print("Calculating for a specific shape")



    rect = Rectangle(20,10)
    print("For rectangle")
    print(f'Area: {rect.area()}')
    print(f'Perimeter:{rect.perimeter()}')



if __name__ == "__main__":
    main()




from abc import ABC, abstractmethod
# from - used to import specific modules into your code
# abc - built in module that provides abstract classes and methods
# ABC - a class in the abc module that serves as the base for all abstract classes
# import - used to bring te imported modules into the 
# current namespace
# abstractmethod- a decorator used to declare a 
# method as abstract, meaning it must be implemented 
# by creating a concrete subclass. 





class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


    @abstractmethod
    def perimeter(self):
        pass




#Define concrete class for Rectangle
class Circle(Shape):
    def __init__(self, pi, radius):
        self.pi= pi
        self.radius= radius


    
    def area(self):
        return self.pi * self.radius**2




    def perimeter(self):
        return 2*(self.pi * self.radius)

    


def main():
    print("Calculating for a specific shape")



    circ = Circle(3.142,10)
    print("For circle")
    print(f'Area: {circ.area()}')
    print(f'Perimeter:{circ.perimeter():.2f}')



if __name__ == "__main__":
    main()



