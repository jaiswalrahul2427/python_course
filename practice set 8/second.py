# Function to convert Celsius to Fahrenheit
def tempe(cel):
    fah = (cel * 9/5) + 32
    return fah

# Taking input from the user
cel = float(input("Enter the temperature in Celsius: "))

# Calling the function and displaying result
print(f"The temperature in Fahrenheit is: {tempe(cel)}")
