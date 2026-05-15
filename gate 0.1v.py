import time
import getpass
username_input = "Admin123"
password_input = "Password321"
A = 0
    
while True:
    
    if A > 7:
        print ("SYSTEM IS LOCKED 🔒!")
        time.sleep(3600)
        continue
    
    if A >= 4:
        print ("to many wrong attempts try again in 10sc")
        time.sleep(10)
    
    username = input("Enter your username: ").strip()
    password = getpass.getpass("Enter your password: ").strip()
    
    if len(username) < 6:
        print ("username should be at least 6 letters")
        A += 1
        continue
    
    if len(password) < 8:
        print("password can't be less than 8 letters")
        A += 1
    
    elif not any (i.isalpha() for i in password):
        print("password must have letters")
        A += 1
    
    elif not any (i.isupper() for i in password):
        print("password must have 1 capital letter")
        A += 1
    
    elif not any (i.isdigit() for i in password):
        print("password much have 1 number")
        A += 1
    elif username_input == username and password_input == password:
        print (f"system-----welcome {username} to the system-----")
        break
    
    else :
        print("wrong password or username!")
        A +=1