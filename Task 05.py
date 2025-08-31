USERNAME = "python"
PASSWORD= "rules"
MAX_ATTEMPTS = 5
attempts = 0
while attempts < MAX_ATTEMPTS :
     username = input("Enter username:")
     password = input("Enter password:")
     if username == USERNAME and password == PASSWORD:
         print("Welcome ")
         break
     else :
         attempts += 1
         print("Wrong username or password")
if attempts == MAX_ATTEMPTS :
     print("Too many attempts, access denied.")