# number = float(input("Enter an integer:"))

# if number < 0:
#     print("Number is a negattive integer")
# elif number >0:
#     print("Number is a positive integer")
# else:
#     print("Number is neither")



# vowels = ("a" or "e" or"i" or"o" or"u")


# letter = (input("Enter a vowel:"))

# if letter == vowels:
#     print("You are right!")
# elif letter != vowels:
#     print("This a consonant")
# elif letter == int:
#     print("This not an alphabet!!!")
# else:
#     print("This neither a number or an alphabet!! Try again!")



#match case so this is how the match case works
#match(literals):
#    case #check something
         #execute a script

# user_name = "john"
# password= "pass"
# is_account_active= True
# is_admin= True

# input_username  = "john"
# input_password = "pass"
# is_account_active= True
# is_admin= True








# match(input_username==user_name, input_password==password, is_account_active, is_admin):
#         case(False,_,_,_):
#             print("Error: user not found!!!")
#         case(True,False,_,_):
#              print("Error: Invalid password")
#         case(True, True, False,_):
#             print("Your account is not active. Please contact support")
#         case(True, True, True, True):
#             print("Welcome Admin! You have full access to the system")
#         case(True, True, True, False):
#             print("Welcome User! You have limited access to thee system")



# account_name = "Daniel Stewart"
# account_password = "Dante"
# is_admin= True



# user_account_name = (input("Enter your name:"))
# user_account_password =(input("Enter your password:"))
# is_admin= True

# match(account_name==user_account_name, account_password==user_account_password, is_admin):
#     case(False,_,_):
#         print("Unknown User, Please contact helpline")
#     case(True, False,_):
#         print("Incorrect password, Try again")
#     case(True, True, False):
#         print("Welcome back!, User")
#     case(True, True, True):
#         print("Welcome back, " + account_name)



# colours_to_show_personalities = ["red" or "blue" or "orange" or "purple"]
# user_input= input("Enter any of these colours(red, blue, orange or purple) to show who you are:")

# if user_input== colours_to_show_personalities:
#     print("Good, you have chosen a colour!")
# elif user_input != colours_to_show_personalities:
#     print("Error: Wrong  value entered! Choose from what you have been given!!!")
# else:
#     if user_input in colours_to_show_personalities:
#         match user_input:
#             case "red":
#                 print("You signify Wrath :)")
#             case "blue":
#                 print("You are smart :)")
#             case "orange":
#                 print("You're jovial :)")
#             case "purple":
#                 print("You're caring :)")

#loops
# for number in range(1,6):
#     print(number)


# # 1. Iterating within a numbers in a list
# numbers= [2,4,6,7,9]
# total= 0

# for no_ in numbers:
#     total +=no_
#     print(f'The total is:{total}')

#2. Iterating within strings
# message= "hello"

# for letters in message:
#     print(letters)  # this way prints each letter in vertical form
#     print(letters, end="") # it prints letters in horizontal 

#Dictionaries
student_scores={
    "john":14,
    "sally": 79,
    "jeff":15,
    "Elikem": 78
}

for student,score in student_scores.items():
    print(student,score)
