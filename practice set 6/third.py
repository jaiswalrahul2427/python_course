#A sapm comment id defined as a test containing following keyword.
#"make a lot of money","buy now","subscribe this","click this". Write a program to detect these spams.

t1="make a lot of money"
t2="buy now"
t3="subscribe this"
t4="click this"

message_enter=input("Enter the message:")

if(t1 in message_enter or t2 in message_enter or t3 in message_enter or t4 in message_enter ):
    print("The spam is defined ")
else:
    print("The spam is not contained")
