import ollama
def ask_llm(system_rules,user_messages,temp):
    response=ollama.chat(
        model="llama3.2",
        options={"temperature":temp},
        messages=[
            {"role":"system","content":system_rules},
            {"role":"user","content":user_messages}
        ]
    )
    answer=response["message"]["content"]
    tokens_in=response["prompt_eval_count"]
    tokens_out=response["eval_count"]
    return answer,tokens_in,tokens_out
def daily_cost(tokens_in,tokens_out):
    cost_per_1000=5
    messages_per_day=2000
    cost_per_message=(tokens_in+tokens_out)/1000*cost_per_1000
    return cost_per_message*messages_per_day

Query="A customers parcel was suppose to arrive yesterday,but it still hasn't delivered"

print("temperature 0")
short_rule="write a polite sentence to customer query with an apology in a one line"


answer,t_in,t_out=ask_llm(short_rule,Query,0)
print("SHORT:",answer)
print("Tokens Sent:",t_in,"Received:",t_out)
print("Daily_Cost:",daily_cost(t_in,t_out))

long_rule="write a warm detailed apology"
answer,t_in,t_out=ask_llm(long_rule,Query,0)
print("\nLONG:",answer)
print("Tokens Sent:",t_in,"Received:",t_out)
print("Daily_Cost:",daily_cost(t_in,t_out))