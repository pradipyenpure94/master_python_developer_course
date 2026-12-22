"""Swap two numbers (without third variable)."""

try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
except ValueError:
    print("Invalid input. Please enter a number.")
else:
    first_number, second_number = second_number, first_number
    print("After swapped numbers:")
    print(f"First Numbers: {first_number}")
    print(f"Second Numbers: {second_number}")
finally:
    print("Operation completed.")
