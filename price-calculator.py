def calculate_discount(price, discount_percent):
	#try:
	if discount_percent >= 20:
		final_price = price * (discount_percent/100)
		print(f"The price after discount is: {final_price}")
	else:
		print(f"The price after discount is: {price}")
	#catch(e):
		#print("Error occured", e)
		
price = float(input("Enter the original price: "))
discount_percent = int(input("Enter the discount percent: "))
calculate_discount(price, discount_percent)
