#conditional statements
#if statement
number_of_students= 12
if number_of_students > 5:
    print("students in class are more than five")


#simulate a user login system
user_name =  "charles_doe"
password = "password"
is_account_active = True
is_admin = True

input_username=(input("Enter Username:" ))
input_password =(input("Enter password:"))

#check if the username is correct
if input_username == user_name:
 #check if password is correct
 if password== password:
 #check if the account is active
  if is_account_active:
    print("Login successful")

#check if user is an admin or not 
 if is_admin:
    print("Welcome Admin! You have full access to the system")
if not is_admin:
    print("Welcome User! You have full access to the system")

if not is_account_active:
    print("Your account is not active. Please contact support")

if input_password != password and input_username != user_name:
    print("Error: Invalid password")
    print("Error: Username not found")
    print("Login unsuccessful")



account_name = "Daniel Stewart"
account_password = "Dante"
user_type1= "admin" 
user_type2 = "user"



user_account_name = (input("Enter your name:"))
user_account_password =(input("Enter your password:"))
user_user_type = (input("admin/user?:"))

if account_name == user_account_name and account_password == user_account_password and user_type1== user_user_type:
    print("Login successful!!!")
else:
    print("Login unsuccessful!!!!!")

    if account_name != user_account_name:
        print("Incorrect Account name!!!")

    if  account_password != user_account_password:
        print("Incorrect Account Password!!!")  

    if  user_type1 != user_user_type : 
        print("Wrong User!!!")
        print("Please try again!!!")
  






    










#conditional statements
#if statement
number_of_students= 12
if number_of_students > 5:
    print("students in class are more than five")


#simulate a user login system
user_name =  "charles_doe"
password = "password"
is_account_active = True
is_admin = True


input_username = "charles_doe"
input_password = "password"

#check if the username is correct
if input_username == user_name and password== password and is_account_active:
    print("Login successful")



  #check if user is an admin or not 
    if is_admin:
        print("Welcome Admin! You have full access to the system")
    if not is_admin:
        print("Welcome User! You have full access to the system")
  #Check if account is active
if not is_account_active:
    print("Your account is not active. Please contact support")

if input_password != password:
    print("Error: Invalid password")

if input_username != user_name:
    print("Error: Username not found")



