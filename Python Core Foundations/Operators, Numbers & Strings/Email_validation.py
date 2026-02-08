"""email =  input("Enter the email id")
for i in range(len(email)):
    if not (email[0].isalnum()):
        print("invalid email id")
        break
    elif "@" not in email or "." not in email:
        print("invalid email id")
        break
    elif email[i] in "!#$%^&*()<>?/|}{~:;":
        print("invalid email id")
        break
    elif not (email.endswith(".com") or email.endswith(".in") or email.endswith(".org")):
        print("invalid email id")
        break
    else:
        print("valid email id")
        break

email =  input("Enter the email id")
pos=0
for i in range(len(email)):
    if email[i]=="@" :
        pos=i       
        break
    if email[0:pos].isalnum() and email[pos+1:].isalpha() and (email.endswith(".com") or email.endswith(".in") or email.endswith(".org")) :
        print("valid email id")
        break
    elif email[i] in "!#$%^&*()<>?/|}{~:;":
        print("invalid email id")
        break"""

import re
def valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.fullmatch(pattern, email):
        return True
    else:
        return False
    
email = input("Enter the email id")
valid_email(email)

