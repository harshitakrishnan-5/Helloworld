# Python program to swap two numbers

def swap_numbers(a, b):
    print(f"Before swapping: a = {a}, b = {b}")
    a, b = b, a  # Swap the values
    print(f"After swapping: a = {a}, b = {b}")

# Get user input
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Call the function
swap_numbers(num1, num2)
