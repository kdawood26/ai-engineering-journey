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
    price_per_1000=8
    enquiries_per_day=5000
    one_enquiry=(tokens_in+tokens_out)/1000*price_per_1000
    return one_enquiry*enquiries_per_day
ticket = "My washing machine shows error code E4 and won't start."
print("temperature 0")
short_rules="Answer the tickect in one line"
answer,t_in,t_out=ask_llm(short_rules,ticket,0)
print("Short:",answer)
print("Sent Token:",t_in,"Received:",t_out)
print("Daily_cost:",daily_cost(t_in,t_out))

long_answer=("Reply to the ticket with detailed step-by-step troubleshooting.")
answer,t_in,t_out=ask_llm(long_answer,ticket,0)
print("\nLong:",answer)
print("Sent token:",t_in,"Received token:",t_out)
print("Daily_cost:",daily_cost(t_in,t_out))

