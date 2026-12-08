order_amount = int(input("Enter Your Amount"))
order_day = input("Enter today week of day ").lower()

is_gold_membership = input("Do you have gold membership ?").lower()

if order_amount >= 1000 and (order_day == "saturday" or order_day == 'sunday'):
    print("Eligible to 20 percent discount")
elif is_gold_membership == "yes":
    print("Eligible to 20 percent discount")
else:
    print("Discount denied")
