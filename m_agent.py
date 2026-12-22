# import ollama

# # ---------- PART 1: the tool (a normal Python function) ----------
# orders = {
#     "A101": "Shipped, arriving in 2 days",
#     "A102": "Delivered",
#     "A103": "Processing in warehouse",
# }

# def get_order_status(order_id: str) -> str:
#     """Get the delivery status of a customer's order.

#     Args:
#         order_id: The order ID, for example A101
#     """
#     return orders.get(order_id.upper(), "Order not found")

# # ---------- PART 2: ask the AI, and GIVE it the tool ----------
# question = "Hi, where is my order A101?"
# messages = [{"role": "user", "content": question}]

# response = ollama.chat(
#     model="llama3.2",
#     messages=messages,
#     tools=[get_order_status],          # ← new: the AI may use this tool
# )

# # ---------- PART 3: did the AI ask to use the tool? ----------
# if response.message.tool_calls:
#     for call in response.message.tool_calls:
#         print("AI wants to call:", call.function.name)
#         print("With:", call.function.arguments)

#         result = get_order_status(**call.function.arguments)    # YOUR code runs it
#         print("Tool result:", result)

#         # ---------- PART 4: give the result back, get the final reply ----------
#         messages.append(response.message)
#         messages.append({"role": "tool", "content": result})
#         final = ollama.chat(model="llama3.2", messages=messages)
#         print("\nFinal reply:", final.message.content)
# else:
#     print("No tool used:", response.message.content)

import ollama
orders={
    "A101":"shipped,arriving in two days",
    "A102":"Delivered",
    "A103":"Dispatched frm warehouse"
}
def get_order_status(order_id,str)->str:
    """get the delivery status of the customer's order.
    Args:order_id:The order id,for Example A102
    """
    return orders.get(order_id.upper(),"Oder not found")
question="Where is my order A101?"
messages={"role":"user","content":question}
response=ollama.chat(
    mode="llama3.2",
    messages=messages,
    tools=[get_order_status]
)
if response.message.tool_calls:
    for call in response.message.tool_calls:
        print("Ai_Calls:",call.function.name)
        print("With:",call.function.argument)