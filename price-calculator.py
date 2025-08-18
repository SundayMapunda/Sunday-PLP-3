#Function definition
def calculate_discount(price, discount_percent):
	try:
		# Validate input values
		if price < 0:
			raise ValueError("Price cannot be negative.")
		if discount_percent < 0:
			raise ValueError("Discount percent cannot be negative.")
			
		if discount_percent >= 20:
			discounted_amount = price * (discount_percent/100)
			final_price = price - discounted_amount
			print(f"The price after discount is: {final_price:.2f}")
		else:
			print(f"No discount applied, the price is: {price:.2f}")
	except ValueError as e:
		print(f"Error: {e}")
	
#Prompt user to input	
price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percent: "))

#Function calling
calculate_discount(price, discount_percent)    
