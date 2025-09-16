#write a program to find the greatest of four number entered by the user.

n1=int(input("Enter the 1 no:"))
n2=int(input("Enter the 2 no:"))
n3=int(input("Enter the 3 no:"))
n4=int(input("Enter the 4 no:"))

if(n1>n2 or n1>n3):
    if(n1>n4):
        print(f"Your first no is greates :{n1}")
    else:
        print(f"Your fourth no is greatest: {n4}")
else:
    if(n2>n3):
        print(f"Your entered second no is greatest: {n2}")
    else:
        print(f"Your entered third no is greatest: {n3}")