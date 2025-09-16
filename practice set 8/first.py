#WAP using functions to find greatest of three numbers.


def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>c and b>c):
        return b
    else:
        return c
    
print(f"The greatest no is: {greatest(5,2,10)}")

