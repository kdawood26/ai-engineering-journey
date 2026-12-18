import ollama
from pydantic import BaseModel,ValidationError
class Lead(BaseModel):
    name:str
    city:str
    product:str
    budget:int
def ask_llm(system_rule,user_messages):
    response=ollama.chat(
        model="llama3.2",
        format="json",
        messages=[
            {"role":"system","content":system_rule},
            {"role":"user","content":user_messages}
        ]
    )
    return response["message"]["content"]
enquires = [
    "Hi, I'm Meena from Coimbatore. Looking for a massage chair for my mother, budget around 150000.",
    "This is Karthik from Chennai, I need an air cooler under 20000.",
    "Hello, I want something for my dad.",
]
rules="""Act as senior lead analyst, 
Only reply in JSON Format in exact shape {"name": "...", "city": "...", "product": "...", "budget": 0},
give me the budget in plain number like rupees EXAMPLE 150000,
if a detail in not in message, use null,never invent values"""
for query in enquires:
    reply=ask_llm(rules,query)
    print(reply)
    try:
        lead=Lead.model_validate_json(reply)
        print(lead.name, "|", lead.city, "|", lead.product, "|", lead.budget)
        if lead.budget >=100000:
            print("premium customer")
    except ValidationError as error:
        print("Hand over this lead to human")
        print(error)
