#write a program which finds out whether a given name is present in a list or not.

name_list=["Aman","Rahul","Anil","Rahul Gupta"]

enter_name=input("Enter the name: ")

if(enter_name in name_list):
    print("Name is present in the list.")
else:
    print("The given name is not present in list")
