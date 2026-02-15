# Importing module
import datetime
import math

# Getting current date and time
current_datetime = datetime.datetime.now()

print("Current Date and Time:", current_datetime)

# Taking user input
number = int(input("Enter a number: "))

# Conditional statement
if number > 0:
    print("The number is Positive")
elif number < 0:
    print("The number is Negative")
else:
    print("The number is Zero")

# Using math module
square_root = math.sqrt(abs(number))
print("Square root of the number is:", square_root)

# Checking time condition
current_hour = current_datetime.hour

if current_hour < 12:
    print("Good Morning!")
elif current_hour < 18:
    print("Good Afternoon!")
else:
    print("Good Evening!")
