#while loops
#usually used for continuous user interaction
#until the user chooses to exit the program
#also runs concurrently until an unacceptable
#condition that may go against te program is met

# running= True
# while running:
#     user_input= input("""Enter something())








# while True:
#     number = int(input("Enter a positive integer:"))

#     if number <0 :
#         print("The program has ended")
#         break 
#     print(f"you entered : {number}")



#Exceptions and how to handle the
#Syntax error
#type error
#Name error


# try:
#     add= "hello class"+ 5
# except TypeError:
#     print("Cannot add string to int")



# #Name error
# Variable=17
# print(Variable)


# try:
#     Double= "Dad is  " +34
# except TypeError:
#     print("You can't add a string to an integer")

# #Name error
# Variable = 17
# try:
#     print(variable)
# except NameError:
#     print("Invalid name")


#Value error
# def get_float_input(prompt):
#     while True:
#         try:
#             value=float(input(prompt)) 
#             return value
#         except ValueError:
#             print("Invalid input. please enter a number")

        



# h=float(input("Enter your value for height:"))
# print(f"the height(h)= {h}cm")
# r=float(input("Enter your value for radius:"))
# print(f"the radius(r)= {r}cm")
# π=float(input("Enter your value for π:" ))
# print(f" the π= {π}")
# volume_of_a_cylinder= ("V=πr²h")
# print(f"the formula for volume is {volume_of_a_cylinder} and we take π={π}")

# list=(π,h,r)
# π=(list[0])
# r=(list[2])**2
# V=π*r*(list[1])
# print(V)
# print()

# try:
#     number= input(int())
# except TypeError:
#     print("This is not a number")


while True:
    try:
        user_height= float(input("Input height:"))
        break
    except ValueError:
        print("Incorrect input, Enter a number")

while True:
    try:
        user_radius= float(input("Input radius:"))
        break
    except ValueError:
        print("Incorrect input, Enter a number")


pi= 3.142
vol_cylinder= pi*user_height*user_radius
print(f"The volume is {vol_cylinder}")
