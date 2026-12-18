
# # print(customer_name)
# # print(type(chair_price))

# Product_name= "Air Cooler"
# price = 55000
# city = "chennai"
# Delivery_status = True

# print(Product_name)
# print(type(Product_name))
# print(type(price))
# print(type(city))
# print(type(Delivery_status))
# # ------------------------------
# price=[40000,30000,50000,100000]
# print(price[0]) #First price
# print(price[-1]) #last price
# print(max(price)) #maxprice
# order={
#     "order_id":100,
#     "customer_name":"velu",
#     "product":"Air_cooler",
#     "amount":45000,
#     "delivery_status":True

# }
# print(order["customer_name"])
# print(order["amount"])
# price=order["amount"]/10
# discount_price=order["amount"]-price
# print(discount_price)
# # print(order["phone"])

# amount=order["amount"]
# if amount>=200000:
#     print("assign to senior sales person")
# elif amount<=50000:
#     print("assign to junior sales person")
# else:
#     print("normal query")
# if Delivery_status==True:
#     print("Delivered")
# else:
#     print("Delivery is Pending")

# weekly_orders = [
#     {"customer": "Karthik",  "product": "Air Cooler",      "amount": 18000,  "delivered": True},
#     {"customer": "Fathima",  "product": "Massage Chair",   "amount": 245000, "delivered": False},
#     {"customer": "Suresh",   "product": "Refrigerator",    "amount": 62000,  "delivered": True},
#     {"customer": "Anitha",   "product": "Washing Machine", "amount": 38000,  "delivered": False},
#     {"customer": "Imran",    "product": "Massage Chair",   "amount": 199000, "delivered": True},
#     {"customer": "Deepa",    "product": "Air Conditioner", "amount": 52000,  "delivered": False},
# ]
# total=0
# for order in weekly_orders:
    
#     if order["amount"]>=150000:
#         print("Senior_Rep")
#         if not order["delivered"]:
#             print(order["customer"] and order["product"],"Follow Up senior")
#         else:
#             print("Delivered Successfully")
#     elif order["amount"]<1500000 and order["amount"] >=500000:
#         print("Standard Rep")
#         if not order["delivered"]:
#             print(order["customer"] and order["product"],"Follow Up Standard Rep")
#         else:
#             print("Delivered Successfully")
#     else:
#         print("Junior rep")
#         if not order["delivered"]:
#             print(order["customer"] and order["product"],"Follow Up junior")
#         else:
#             print("Delivered Successfully")
#             total= total+order["amount"]
# print("total_revenue :", total)
#-------------------------------------------------------------
# DAY 1 FINAL TEST
december_orders = [
    {"order_id": 1, "customer": "Arun",    "city": "Chennai",    "product": "Massage Chair",   "amount": 210000, "is_delivered": True},
    {"order_id": 2, "customer": "Banu",    "city": "Coimbatore", "product": "Air Cooler",      "amount": 16000,  "is_delivered": False},
    {"order_id": 3, "customer": "Charles", "city": "Chennai",    "product": "Refrigerator",    "amount": 58000,  "is_delivered": True},
    {"order_id": 4, "customer": "Divya",   "city": "Madurai",    "product": "Massage Chair",   "amount": 185000, "is_delivered": False},
    {"order_id": 5, "customer": "Elango",  "city": "Chennai",    "product": "Washing Machine", "amount": 34000,  "is_delivered": True},
    {"order_id": 6, "customer": "Farhan",  "city": "Coimbatore", "product": "Air Conditioner", "amount": 47000,  "is_delivered": True},
    {"order_id": 7, "customer": "Gayathri","city": "Chennai",    "product": "Massage Chair",   "amount": 265000, "is_delivered": False},
    {"order_id": 8, "customer": "Hari",    "city": "Madurai",    "product": "Air Cooler",      "amount": 15500,  "is_delivered": True},
    {"order_id": 9, "customer": "Ishaq",   "city": "Chennai",    "product": "Refrigerator",    "amount": 72000,  "is_delivered": False},
    {"order_id": 10,"customer": "Janani",  "city": "Coimbatore", "product": "Washing Machine", "amount": 39000,  "is_delivered": True},
]
total=0
biggest=december_orders[0]
undelivered_value=0
chennai_count=0
for order in december_orders:
    total=total+order["amount"]
    if order["amount"]>biggest["amount"]:
        biggest=order
    if not order["is_delivered"]:
        print("follow_up",order["order_id"],order["customer"],order["city"],order["product"])
        undelivered_value=undelivered_value+order["amount"]
    if order["city"]=="Chennai":
        chennai_count=chennai_count+1
print(total)
print("Biggest_Order",biggest["customer"],biggest["amount"])
print(chennai_count)
print(undelivered_value)


