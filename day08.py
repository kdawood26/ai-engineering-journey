import ollama
def ask_llm(system_rules,user_message,temp):
    response=ollama.chat(
        model="llama3.2",
        options={"temperature": temp},
        messages=[
            {"role":"system","content":system_rules},
            {"role":"user","content":user_message}
        ]
    )
    return response["message"]["content"]

rule="write a short marketing message, Reply in one line"
question="write a one line welcome message on massage chair showroom"
print("temperature 0")
for i in range(3):
    print(ask_llm(rule,question,0))
print("\n temperature 1")
for i in range (3):
    print(ask_llm(rule,question,1))
