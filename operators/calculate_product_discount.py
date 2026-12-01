"""Calculate product discount."""

price = 2000
discount_percentage = 15

discount = price * discount_percentage / 100
final_price = price - discount
print(f"Product Price: {price}")
print(f"Discount % : {discount_percentage}")
print(f"Final Price with Discount: {final_price:.2f}")
