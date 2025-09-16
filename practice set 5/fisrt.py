#write a program to create a disc to hindi words with value as their English translation. provide user with an option to look it up.

words={
    "kitab":"book",
    "kursi":"chair",
    "billi":"cat"
}
enter=input("Enter the hindi word-kitab,kursi,billi:")
search=words.get(enter)
print(f"Your are searching for {enter} that english value is: {search}")
