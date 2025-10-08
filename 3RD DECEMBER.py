# Encapsulation is a principle that helps keep the
# internal implementation of classes and objects private 
# helping to protect data from external interference .

# It also helps prevent the accidental organisemalicious changes 
# to an object's  internal state.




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
    def __init__(self, pi, radius:float):
        self.__pi= pi
        self.__radius= radius

    
    @property
    def radius(self)->float:
        return self.__radius


    @radius.setter
    def radius(self, radius:float):
        if radius>0:
            self.__radius= radius
        
        else:
            raise ValueError("Radius must be greater than 0")


    

    @property
    def pi(self):
        return self.__pi


    @pi.setter
    def pi(self, pi):
        if pi>0:
            self.__pi= pi
        
        else:
            raise ValueError("Pi must be greater than 0")


    
    def area(self):
        return self.__pi * self.__radius**2




    def perimeter(self):
        return 2*(self.__pi * self.__radius)

    


def main():
    print("Calculating for a specific shape")



    circ = Circle(3.142,10)
    print("For circle")
    print(f'Area: {circ.area()}')
    print(f'Perimeter:{circ.perimeter():.2f}')



if __name__ == "__main__":
    main()






from abc import ABC, abstractmethod

class Shape(ABC):
    def __init__(self, color:str = "blue"):
    self.__color= color




@property
def color(self) ->  str:
    return self.__color

@color.setter
def color(self,color:str):
    return self.__color


@abstractmethod 
def area(self):
    pass


@abstractmethod 
def perimeter(self):
    pass



class Circle(Shape):
    def __init__(self, pi, radius:float):
        self.__pi= pi
        self.__radius= radius

    
    @property
    def radius(self)->float:
        return self.__radius


    @radius.setter
    def radius(self, radius:float):
        if radius>0:
            self.__radius= radius
        
        else:
            raise ValueError("Radius must be greater than 0")


    

    @property
    def pi(self):
        return self.__pi


    @pi.setter
    def pi(self, pi):
        if pi>0:
            self.__pi= pi
        
        else:
            raise ValueError("Pi must be greater than 0")


    
    def area(self):
        return self.__pi * self.__radius**2




    def perimeter(self):
        return 2*(self.__pi * self.__radius)

    


def main():
    print("Calculating for a specific shape")



    circ = Circle(3.142,10)
    print("For circle")
    print(f'Area: {circ.area()}')
    print(f'Perimeter:{circ.perimeter():.2f}')



if __name__ == "__main__":
    main()







