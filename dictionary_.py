dis={ "name":"rahul",
     "date":["28/09/2004"],
     "add":"basti"

}
print(dis)
print(dis.items())
print(f"The value of key is: {dis.values()}")
print(f"\nThe key is: {dis.keys()}")
dis.update({
    "name":"Aman","date":["01/01/2001"]})
print(f"\nAfter changing the dictonary:{dis}")

print(dis.get('name'))
print(dis.get('nae_')) #print none if the given item is not present in dictionary
#the get and index are some but there is one different that if the name of item is not find in dic then index give syntex error
print(dis["name"])
#print(dis["nae_"]) it's give error

