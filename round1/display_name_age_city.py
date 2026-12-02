"""Write a program to display your name, age, city and profession."""

name = input("Enter the name: ")
age = int(input("Enter the age: "))
city = input("Enter the city: ")
profession = input("Enter the profession: ")

print("\nEmployee Information:")
print("-" * 20)
print(f"Name        : {name}")
print(f"Age         : {age}")
print(f"City        : {city}")
print(f"Profession  : {profession}")
