password=input("Enter your password:")
lp=len(password)
for i in range(lp):
    if password[i].isupper():
        char=+1
    if password[i].isdigit():
        num=+1
if lp>=8 and char==1 and num==1:
    print("Medium password")
elif lp<8 and (char<1 or num<1):
    print("Weak password")
elif lp>=8 and char>1 and num>1:
    print("Strong password")