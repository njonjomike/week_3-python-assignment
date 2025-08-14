def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price

while True:
    # Get user input
    price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Call the function
    final_price = calculate_discount(price, discount_percent)

    # Check and print message
    if discount_percent >= 20:
        print(f"Discount applied! Final price: {final_price}")
    else:
        print(f"No discount applied. Original price: {final_price}")

    # Ask if the user wants to check another item
    choice = input("Do you want to calculate another discount? (yes/no): ").lower()
    if choice == "no":
        print("Goodbye!")
        break
