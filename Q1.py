username=input("Enter username: ")
if len(username)<5:
    print("Invalid username: Minimum 5 characters required")
elif username.strip()==" ":
    print("Invalid username: cannot contain only spaces")
elif username.lower()=="admin":
    print("Invalid username: Admin is not allowed")
else:
    print("Valid username")
