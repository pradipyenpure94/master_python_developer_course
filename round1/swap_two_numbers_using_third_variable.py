"""Swap two numbers (using third variable)."""

try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
except ValueError:
    print("Invalid input. Please enter a number.")
else:
    temp = first_number
    first_number = second_number
    second_number = temp
    print("After swapped numbers:")
    print(f"First Number: {first_number}")
    print(f"Second Number: {second_number}")
finally:
    print("Operation completed.")
