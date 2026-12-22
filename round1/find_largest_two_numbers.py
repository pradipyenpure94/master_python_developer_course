"""Find the largest of two numbers."""

try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
except ValueError:
    print("Invalid input. Please enter a number.")
else:
    if first_number >= second_number:
        print(f"Largest Number: {first_number}")
    else:
        print(f"Largest Number: {second_number}")
finally:
    print("Operation completed.")
