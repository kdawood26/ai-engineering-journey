
import csv
from collections import defaultdict

file_name = "sample_orders.csv"

total_sales = 0
orders_by_city = defaultdict(int)
undelivered_orders = []
errors = []

with open(file_name, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for order in reader:

        try:
            # Read and validate all fields
            order_id = order["order_id"].strip()
            city = order["city"].strip()
            amount = float(order["amount"])
            status = order["status"].strip().lower()

            # Check for missing values
            if not order_id:
                raise ValueError("Order ID is missing")

            if not city:
                raise ValueError(f"City is missing for order {order_id}")

            if not status:
                raise ValueError(f"Delivery status is missing for order {order_id}")

            # Process valid orders
            total_sales += amount
            orders_by_city[city] += 1

            if status != "delivered":
                undelivered_orders.append(order_id)

        except (ValueError, AttributeError, TypeError, KeyError) as e:
            errors.append(f"Error in order {order.get('order_id', 'Unknown')}: {e}")

print("\n===== SALES REPORT =====")
print(f"Total sales: ₹{total_sales:,.2f}")

print("\nCity-wise orders:")
for city, count in orders_by_city.items():
    print(f"{city}: {count}")

print("\nUndelivered orders:")
for order_id in undelivered_orders:
    print(order_id)

print("\n===== ERROR REPORT =====")
for error in errors:
    print(error)
