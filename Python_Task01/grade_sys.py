'''name=input("Enter your name:")
mark=[]
for i in range(3):
    mark.append(int(input("Enter your mark:")))

avg=sum(mark)/3
if avg>=75:
    print("Grade A")
elif avg>=60:
    print("Grade B")
elif avg>=50:
    print("Grade C")
elif avg>=40:
    print("Grade Fail")'''

name=input("Enter your name:")
subject1=int(input("Enter your mark for subject 1:"))
subject2=int(input("Enter your mark for subject 2:"))   
subject3=int(input("Enter your mark for subject 3:"))
avg=(subject1+subject2+subject3)/3
if avg>=75:
    print("Grade A")    
elif avg>=60:
    print("Grade B")
elif avg>=50:
    print("Grade C")
elif avg>=40:
    print("Grade Fail")