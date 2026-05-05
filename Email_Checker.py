#defining the function

def email_checker(email):
    #we are going to validate the '.' and '@'

    if ('.' in email) and ('@' in email):
        print("Valid Gmail")

    else :
        print("Invalid Gmail")
data = True        

while(data):
    x = input("Enter the email::")
    email_checker(x)
    inpt = int(input("0:for exit and 1:for continue:"))
    if inpt == 0:
        data = False
        break;

