import ollama
def ask_llm(system_rules,user_reviews):
    response=ollama.chat(
        model="llama3.2",
        messages=[
            {"role":"user","content":system_rules},
            {"role":"user","content":user_reviews}
            ])
    return response["message"]["content"]

system= [
    {"customer": "Lakshmi", "review": "The air conditioner cools the room in 5 minutes. Very happy with it!"},
    {"customer": "Bala",    "review": "The washing machine is making a loud noise from day one. Very disappointed."},
    {"customer": "Noor",    "review": "Delivery was on time. Product is okay, nothing special."},
    {"customer": "Gopi",    "review": "Best refrigerator I have ever bought. Worth every rupee."},
    {"customer": "Revathi", "review": "The TV remote stopped working in a week and customer care did not respond."},
]
rule="classify the customers review in positive,negative or neutral, reply with one word"
positive=0
negative=0
neutral=0
for review in system:
    label=ask_llm(rule,review["review"]).strip().lower()
    print(review["customer"],label)
    if "positive" in label:
        positive=positive+1
    elif "negative"in label:
        negative=negative+1    
    else:
        neutral=neutral+1
print(review["customer"],"-->",label)
print("postive:",positive,"--","negative:",negative,"--","neutral:",neutral)

