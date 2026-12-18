# Write a function print_receipt(customer, phone_model, price) that prints:
# Customer: Arjun
# Phone: iPhone 15
# Price: ₹ 79900
# Thank you for shopping with us!
# def print_receipt(customer,phone_model,price):
#     print("Customer:",customer,"Phone:",phone_model,"Cost:",price)
#     print("Thank you for shopping with us!")

# print_receipt("Arjun","iPhone15",79900)
# print_receipt("Ravi","Samsung",79900)
# print_receipt("Prabhu","OnePlus",79900)
# print_receipt("Arjun","iPhone15")


# Write a function check_stock(phone_model, quantity) that prints:
# "<model>: Out of stock ❌" if quantity is 0
# "<model>: Low stock ⚠️ Only <quantity> left" if quantity is less than 5
# "<model>: In stock ✅" otherwise

# Test it with: ("Samsung S24", 0), ("OnePlus 12", 3), ("iPhone 15", 20).

# def check_stock(phone_model,quantity):
#     if quantity==0:
#         print(phone_model,"Out of Stock",quantity)
#     elif quantity<5:
#         print(phone_model,"Low Stock",quantity)
#     else:
#         print(phone_model,"In stock",quantity)
# check_stock("Samsung S24", 0)
# check_stock("OnePlus 12", 3)
# check_stock("iPhone 15", 20)

# festival_stock = [
#     {"model": "iPhone 15",   "price": 79900, "discount_percent": 10},
#     {"model": "Samsung S24", "price": 70000, "discount_percent": 5},
#     {"model": "OnePlus 12",  "price": 60000, "discount_percent": 0},
# ]
# def apply_discount(price,discount_percentage):
#     discount=price*discount_percentage/100
#     return price-discount
# def is_premium(price):
#     if price>=70000:
#         return True
#     else:
#         return False
# total = 0
# for stock in festival_stock:
#     new_price=apply_discount(stock["price"],stock["discount_percent"])
#     total=total+new_price
#     print(stock["model"],new_price,"premium" if is_premium(new_price)else "")
# print(total)

# deliveries = [
#     {"customer": "Ravi",   "city": "Chennai", "price": 20000},
#     {"customer": "Meena",  "city": "Madurai", "price": 15000},
#     {"customer": "Faisal", "city": "Trichy",  "price": 30000},
# ]
# def final_price(price,city):
#     if not city=="Chennai":
#         return price+500
#     else:
#         return price
# total=0
# for delivery in deliveries:
#     fp=final_price(delivery["price"],delivery["city"])
#     print(delivery["customer"],fp)
#     total=total+fp
# print(total)
prices = ["45000", "abc", "72000", "", "15000"]
total = 0 
for price in prices:
    try:
        new = int(price)
        total=total+new
    except:
        print("Skipping the not required values=", price)
print("New total price:",total)
