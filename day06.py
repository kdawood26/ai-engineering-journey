# import json
# import ollama
# def ask_llm(system_rules,user_messages):
#     response=ollama.chat(
#         model = "llama3.2",
#         format="json",
#         messages=[
#             {"role":"system","content":system_rules},
#             {"role":"user","content":user_messages}
#         ]
#     )
#     return response["message"]["content"]
# rules="""(Your a complaint manager, who receive and answer all complaints,based on complaints category, how urgency it is and a short summary on it in a one liner, Reply ONLY on JSON Format, keep answers short)"""
# reply=ask_llm(rules,"my massage chair delivered 10 days late nobody informed me")
# print(reply)
# data=json.loads(reply)
# print(data["category"])
# print(data["urgency"])
# print(data["summary"])














import json
import ollama
def ask_llm(system_rules,user_question):
    response=ollama.chat(
        model="llama3.2",
        format="json",
        messages=[
            {"role":"system","content":system_rules},
            {"role":"user","content":user_question}
        ]
    )
    return response["message"]["content"]
rules="""(Act as an sales enquires receiver, collect name,city,product and budget from the customer,
Reply ONLY ON JSON FORMAT, for each answer reply on one word )"""
reply=ask_llm(rules,"Hi, I'm Meena from Coimbatore. I'm looking for a massage chair for my mother, my budget is around 1.5 lakh.").strip().lower()
print(reply)
data=json.loads(reply)
print(data["name"])
print(data["city"])
print(data["product"])
print(data["budget"])
if data["city"]=="coimbatore":
    print("Assign lead to coimbatore branch")