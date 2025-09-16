#WA python function to remove a given word from a list ad strip it at the same time.

def removefun(l,word):
    n=[]
    for item in l:
        if not(item==word):
            n.append(item.strip(word))
    return n
l=["rahul","pawan","an","rohan"]


print(removefun(l,"an"))