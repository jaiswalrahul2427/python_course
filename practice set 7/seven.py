#Write a program to print the following star pattern.
#    *
#   ***
#   ***** for n=3

n=int(input("Enter the number:"))
a=1
for i in range(1,n+3,2):
    print(" "*(n-a),end="")
    print("*"*i)
    a+=1


  
