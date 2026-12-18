# weekly_orders=[
#     {"customer_name":"ravi","product":"air_cooler","price":45000,"delivery":True},
#     {"customer_name":"prabhu","product":"car","price":245000,"delivery":False},
#     {"customer_name":"jagan","product":"fridge","price":75000,"delivery":True},
#     {"customer_name":"vicky","product":"bike","price":145000,"delivery":False},
# ]
# total=0
# for order in weekly_orders:
#     total=total+order["price"]
#     if order["price"]>=150000:
#         print("Assign to senior",order["customer_name"],"-->", order["product"])
#     elif order["price"]>=100000:
#         print("Assign standard",order["customer_name"],"-->",order["product"])
#     else:
#         print("Assign to junior",order["customer_name"],"-->",order["product"])
#     if not order["delivery"]:
#         print("follow up:",order["customer_name"],order["product"],order["price"])
#     else:
#         print("Delivery Successful")
# print(total)
service_bills = [
    {"bill_id": 1, "customer": "Ramesh",  "branch": "Velachery",  "service": "General Service",   "bill_amount": 2500,  "is_paid": True},
    {"bill_id": 2, "customer": "Salma",   "branch": "Tambaram",   "service": "Engine Repair",     "bill_amount": 18500, "is_paid": False},
    {"bill_id": 3, "customer": "Kumar",   "branch": "Velachery",  "service": "Oil Change",        "bill_amount": 900,   "is_paid": True},
    {"bill_id": 4, "customer": "Nithya",  "branch": "Anna Nagar", "service": "Brake Replacement", "bill_amount": 4200,  "is_paid": False},
    {"bill_id": 5, "customer": "Vignesh", "branch": "Tambaram",   "service": "General Service",   "bill_amount": 2800,  "is_paid": True},
    {"bill_id": 6, "customer": "Ayesha",  "branch": "Velachery",  "service": "Clutch Repair",     "bill_amount": 7600,  "is_paid": False},
    {"bill_id": 7, "customer": "Manoj",   "branch": "Anna Nagar", "service": "Oil Change",        "bill_amount": 850,   "is_paid": True},
    {"bill_id": 8, "customer": "Preethi", "branch": "Tambaram",   "service": "Engine Repair",     "bill_amount": 21000, "is_paid": True},
]
total_bill=0
smallest=service_bills[0]
velachery_bill_count=0
pending_payment=0
for bill in service_bills:
    total_bill=total_bill+bill["bill_amount"]
    if bill["bill_amount"]<smallest["bill_amount"]:
        smallest=bill
    if bill["branch"]=="Velachery":
        velachery_bill_count=velachery_bill_count+1
    if not bill["is_paid"]:
        print("Payment_Reminder:",bill["bill_id"],bill["customer"],bill["branch"],bill["bill_amount"])
        pending_payment=pending_payment+bill["bill_amount"]
print("Total_bill_for_the_week:",total_bill)
print("Smallest_bill:",smallest["customer"],smallest["bill_amount"])
print("Velachery_bill_count:",velachery_bill_count)
print("pending_payment:",pending_payment)
# -------------------------------------
# def apply_discount(price, discount_percentage):
#     discount_amount = price * discount_percentage * 0.01
#     discounted_price = price - discount_amount
#     return discounted_price

# def is_premium(price):
#     return True if price >= 70000 else False

# total_price = 0

# for stock in festival_stock:
#     discounted_price = apply_discount(stock['price'], stock['discount_percent'])
#     total_price = total_price + discounted_price
#     # x = is_premium(discounted_price)

#     print(stock['model'], stock['price'], "premium" if is_premium(discounted_price) else "")

# print("total sale price is", total_price)
