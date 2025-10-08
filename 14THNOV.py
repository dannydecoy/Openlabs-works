# Classes
# These are used for creating blueprints or templates in OOP's.
# It basically defines the attributes(properties) and methods(functions within the blueprint)
# that the objects created from the class will have

#The methods are the functions that belong to the class
#and define the behaviour of the object.abs

#Syntax
class ClassName:
    def __init__(self, age, complexion, height):
        pass

# class Car:
#     def __init__(self, model, colour, engine):
#         self.model=model
#         self.colour=colour
#         self.engine=engine
    

#     def display_info(self):
#         return f'car model: {self.model}, car colour:{self.colour}, car engine: {self.engine}'


# sally_car= Car('Nissan', 'blue', 'V8')
# print(sally_car.display_info())


class person:
    def __init__(self, firstName, LastName, dreamcar, maritalstatus):
        self.firstName=firstName
        self.LastName=LastName
        self.dreamcar=dreamcar
        self.maritalstatus=maritalstatus

    
    def display_info(self):
        return f'My name is:{self.firstName}, My last name is:{self.LastName}, My dream car is:{self.dreamcar}, I am:{self.maritalstatus}'

Person_Danny=person('Daniel', 'Gyebi', 'Ford F150', 'not married')
print(Person_Danny.display_info())


#  Design and implement a simple banking system with the following 
#  Holder's name and initial balance 
#  create a method  t0 deposit money into account 
#  create a method to withdraw money from the account 
#  create the current account balance 
#  display a menu for user interaction for the user interaction
#  for the menu:
#     1. Create an account 
#     2.deposit
#     3.withdraw
#     4.Check account balance
#     5.Exit



