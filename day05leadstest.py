import ollama
def ask_llm(system_rules,user_messages):
    response=ollama.chat(
        model="llama3.2",
        messages=[
            {"role":"user","content":system_rules},
            {"role":"user","content":user_messages}
        ]
    )
    return response["message"]["content"]
tickets = [
    {"ticket_id": "T1", "text": "I was charged twice for my refrigerator order."},
    {"ticket_id": "T2", "text": "My washing machine shows error code E4 and won't start."},
    {"ticket_id": "T3", "text": "It's been 9 days and my air cooler still hasn't arrived."},
    {"ticket_id": "T4", "text": "The massage chair remote is not responding to any button."},
    {"ticket_id": "T5", "text": "Please send me the GST invoice for my last purchase."},
]
rules="classify the customers tickets are based on billing, delivry or technical,answer in one word"
billing =0
delivery=0
technical=0
for texts in tickets:
    label=ask_llm(rules,texts["text"]).strip().lower()
    print(texts["ticket_id"],label)
    if "billing" in label:
        billing=billing+1
    elif "delivery" in label:
        delivery=delivery+1
    else:
        technical+=1
print(texts["ticket_id"],"-->",label)
print("Billing:",billing,"--","delivery:",delivery,"--","technical:",technical)