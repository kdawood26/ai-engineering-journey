# from pydantic import BaseModel
# class Lead(BaseModel):
#     name:str
#     city:str
#     product:str
#     budget:int
# reply = '{"name": "Meena", "city": "Coimbatore", "product": "massage chair", "budget": "150000"}'
# lead=Lead.model_validate_json(reply)
# print(lead.name)
# print(lead.city)
# print(lead.budget)
# print(lead.budget+7000)

# bad_reply='{"name": "Meena", "product": "massage chair", "budget": "1.5lakh"}'
# lead2=lead.model_validate_json(bad_reply)
# print(lead2.name)
# print(lead2.city)
# print(lead2.budget)
# print(lead2.budget+5000)

from pydantic import BaseModel,ValidationError
class Lead(BaseModel):
    name:str
    city:str
    product:str
    budget:int
reply = '{"name": "Meena", "city": "Coimbatore", "product": "massage chair", "budget": "150000"}'
lead=Lead.model_validate_json(reply)
print(lead.name)
print(lead.city)
print(lead.budget)
print(lead.budget+7000)
bad_reply='{"name": "Meena", "product": "massage chair", "budget": "1.5lakh"}'
try:
    lead2=Lead.model_validate_json(bad_reply)
    print(lead2.name,lead2.city,lead2.budget)
except ValidationError as error:
    print("bad reply is bad data,skipped")
    print(error)
print("Program_Continues!")
