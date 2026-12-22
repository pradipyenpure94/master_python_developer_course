"""Add two numbers."""

try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
except ValueError:
    print("Invalid input. Please enter a number.")
else:
    result = first_number + second_number
    print(f"Addition: {result:.2f}")
finally:
    print("Operation completed.")
