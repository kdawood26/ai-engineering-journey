# shipment = {
#     "tracking_id": "TRK5521",
#     "status": "Out for delivery",
#     "customer": {
#         "name": "Fathima",
#         "address": {
#             "street": "12 Anna Salai",
#             "city": "Chennai",
#             "pincode": "600002"
#         }
#     },
#     "items": ["Massage Chair", "Cushion Cover"],
#     "delivery_partner": {
#         "name": "Suresh",
#         "phone": "9000011111"
#     }
# }
# print(shipment["status"])
# print(shipment["customer"]["name"])
# print(shipment["customer"]["address"]["pincode"])
# print(shipment["items"][1])
# print(shipment["delivery_partner"]["phone"])

# import json
# llm_reply = '{"category": "Delivery Delay", "urgency": "high", "customer": {"name": "Anitha", "city": "Madurai"}}'
# print(type(llm_reply))
# result=json.loads(llm_reply)
# print(type(result))
# print(result["category"])
# print(result["customer"]["city"])
# if result["urgency"] == "high":
#   print("Escalate:",result["customer"]["name"])
# import json

# orders = [
#     {"customer": "Ravi", "amount": 45000},
#     {"customer": "Priya", "amount": 92000}
# ]

# with open("orders.json", "w") as file:
#     json.dump(orders, file, indent=4)

# print("Saved ✅")
import json
contacts = [
    {"name": "Karthik", "phone": "9876500001", "city": "Chennai"},
    {"name": "Meena",   "phone": "9876500002", "city": "Madurai"},
    {"name": "Imran",   "phone": "9876500003", "city": "Chennai"}
]
# import json
with open("contacts.json","w")as file:
    json.dump(contacts,file,indent=4)
print("SAVED!")

# import json
with open("contacts.json","r")as file:
    contacts=json.load(file)
for contact in contacts:
    if contact["city"]=="Chennai":
        print(contact["name"],contact["phone"])