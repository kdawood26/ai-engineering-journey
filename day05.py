# import os
# from dotenv import load_dotenv
# from google import genai
# load_dotenv()                                   
# client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# # response=client.models.generate_content(
# #     model="gemini-3.5-flash",
# #     contents="Explain what an API is in one sentence, for a sales manager."

# # )
# # # print(response.text)

# # for m in client.models.list():
# #     # print(m.name)














# # def ask_gemini(prompt):
# #     try:
# #         response=client.models.generate_content(
# #             model="gemini-3.5-flash",
# #             contents=prompt)
# #     except Exception:
# #         print("Main model is busy using secondary")
# #         response=client.models.generate_content(
# #             model="gemini-3.5-flash-lite",
# #             contents=prompt)
# #     return response.text

# # complaints = [
# #     "My massage chair was delivered 10 days late and nobody informed me.",
# #     "The air cooler stopped working after 2 days.",
# #     "Your sales person promised free installation but now you are charging me.",
# #     "a discount, a technician visit or a refund sir."
# # ]
# # for complaint in complaints:
# #     prompt= ("You are a polite customer service manager. "
# #           "Write a short 2-sentence reply to this complaint. "
# #           "First apologise. Then choose exactly ONE solution from: "
# #           "a discount, a technician visit, or a refund. "
# #           "Pick the one that best fits this specific problem. "
# #           "Do NOT list multiple options. "
# #           "Complaint: " + complaint)
# #     reply=ask_gemini(prompt)
# #     print("complaints:",complaint)
# #     print("Reply:",reply)
# #     print("--------------")
    














# def ask_gemini(prompt):
#     response=client.models.generate_content(
#         model="gemini-3.5-flash",
#         contents=prompt
#     )
#     return response.text
# complaints = [
#     "My massage chair was delivered 10 days late and nobody informed me.",
#     "The air cooler stopped working after 2 days.",
#     "Your sales person promised free installation but now you are charging me.",
#     "a discount, a technician visit or a refund sir."
# ]
# for complaint in complaints:
#     prompt="You are a polite customer service manager. "
#     "Write a short 2-sentence reply to this complaint. "
#     "First apologise. Then choose exactly ONE solution from: "
#     "a discount, a technician visit, or a refund. "
#     "Pick the one that best fits this specific problem. "
#     "Do NOT list multiple options. "
#     "Complaint: " + complaint
#     complaints="complaint:",complaint
#     reply="Reply:",ask_gemini(prompt)
# print(complaints)
# print(reply)
# print("--------")

# import ollama
import ollama

# def ask_llm(prompt):
#     response = ollama.chat(
#         model="llama3.2",
#         messages=[{"role": "user", "content": prompt}]
#     )
#     return response["message"]["content"]

# print(ask_llm("Explain what an API is in one sentence."))














def ask_llm(prompt):
    response=ollama.chat(
        model="ollama-3.2",
        message=({"role":"user","content":"prompt"})
    )
    return response["message"]["content"]

leads = [
    {"name": "Arjun",   "message": "I want to buy the massage chair this weekend. What payment options do you have?"},
    {"name": "Kavya",   "message": "Just browsing, maybe next year."},
    {"name": "Rahim",   "message": "Can you share the price list? Comparing with another brand."},
    {"name": "Sneha",   "message": "My father needs it urgently for back pain. Can you deliver tomorrow?"},
    {"name": "Vinoth",  "message": "Not interested, please stop calling."},
]
for lead in leads:
    prompt=("For each one, write a prompt to classify the message as Hot, Warm or Cold, and name and label and reply with only that one word.",+ lead)
    