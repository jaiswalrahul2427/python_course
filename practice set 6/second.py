#Write a program to find out wheather a student has passed or failed if it requires a total of 40% and at least 33% in each subject to pass.
#Assume 3 subject and take marks as an input from the user.


n1=int(input("Enter the mark of first subject:"))
n2=int(input("Enter the mark of second subject:"))
n3=int(input("Enter the mark of third subject:"))

if(((n1+n2+n3)*100/300)>33):
    print("You are passed")
else:
    print("You are failed")

print(n1+n2+n3)