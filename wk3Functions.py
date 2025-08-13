# function to calculate the final price after applying a discount
# if the discount percentage is 20% or more, it applies the discount
# otherwise, it returns the original price
def calculate_discount (price, discount_percent):
   if discount_percent >= 20:
        discount = price * discount_percent / 100
        final_price = price - discount
        return f"Price after discount: {final_price}"
   else:
        return f"Price: {price}"

# the user inputs the price and discount percentage
price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))
print (calculate_discount (price, discount_percent))