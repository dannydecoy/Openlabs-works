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
