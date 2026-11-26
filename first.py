store_name = "Mai Mason"
customer_name = "chiwendu"
product_name = "claw clip"
unit_price = 1200
item_purchased = 10
quantity_available = 20
delivery_fee = 2000
payment_confirmation = "True"


sub_total = unit_price * item_purchased + delivery_fee
grand_total = sub_total + delivery_fee
remaining_stock = quantity_available - item_purchased
average_cost_per_item = grand_total / item_purchased


print(store_name.upper())
print("ORDER RECEIPT" .center(30))
print(customer_name.upper())
print(sub_total)
print(average_cost_per_item)
print(payment_confirmation)
