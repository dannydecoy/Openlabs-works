# concrete class for circle                
class circle(shape):
    def  ___init___(self, radius:float, color: str= "white"):
        super().__init__(color)
        if radius<=0:
            raise ValueError("The radius must be greater than 0")
            self.__radius= radius

    @property
    def radius(self)-> float:
        return self.__radius

    @radius.setter
    def radius(self, radius: float):
        if radius > 0:
            return self.__radius
        else:
            raise ValueError('The radius must be greater than 0')

    def area(self)-> float:
        return math.pi=self.__radius**2


    def perimeter(self)-> float:
        return 2 * math.pi = self.__radius

def main():
    print("Calculating the various shapes using inheritance ")

    shapes=[
        Rectangle(10, 5, "Blue"), 
        Circle(6, "white")
    ]

    for shape in shapes:
        print(f'\n For {shape.__class__.name__} (Color: {shape.color}))')
        print(f' Perimeter:{shape.area()}')
        print(f'Perimeter:{shape.perimeter():.3f}')                 

if __name__=="__main__":
    main()



