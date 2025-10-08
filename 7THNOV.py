# A Python function is a block of code that:
# a. Performs a specific task
# b. Can be called multiple times
# c. Accepts inputs as arguments 
# d. Returns outputs as values

# Types
# a. Inbuilt
# Common examples include
# (print(), len(), max(), min(), type(), int(), float(), str())
# (abs(), sorted(), round(), zip(), etc)

my_list=[1,2,3,4,5,45,6555,8,67]
pi= 3.142
output= -23
output1= 45.5

print(len(my_list))
print(type(my_list))
print(max(my_list))
print(min(my_list))
print(abs(output))
print(sorted(my_list))

print(f'{pi:4f}')
print(round(pi, 4))

my_list=[1,2,4,5,45,6555,8,67]
print(sum(my_list))

firnames=["Sally", "Lucy", "Remy", "Others"]
lnames=["Sal", "Luc", "Rem", "Surnames"]
ages=[12,10,5,9094]
print(list(zip(firnames, lnames, ages)))



#b.User-defined
# Code usually written by the developer or programmer
# and can be reused as many times as possible by making
# a reference to the function name

#Syntax
def function_1():
    print("This is a basic function")

#Arguments in functions
def person(firstName, LastName):
    print("My name is" + " " + firstName +  " " + LastName)

person("Daniel", "Gyebi")


def add(a,b):
    print(f'The answer is {a+b}.')
add(1,2)


#Write a basic function to find the sum of any 
#two static integers

the_list=[1,2,3,4,5,6]
def add(a,b):
    print(the_list[a]+the_list[b])
add(5,2)
