# password lock 

password = "love everyone"
trials = 3
entered_password = input("Enter the password: ")

while entered_password != password and trials > 1:
    trials -= 1
    print(f"Incorrect password. You have {trials} trials left.")
    entered_password = input("Enter the password: ")
    
if entered_password == password:
    print("Password correct. Access granted.")
else:
    print("Access denied.")