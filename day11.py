import ollama
import math
def similarity(a,b):
    dot=sum(x*y for x,y in zip(a,b) )
    size_a=math.sqrt(sum(x*x for x in a))
    size_b=math.sqrt(sum(y*y for y in b))
    return dot/(size_a*size_b)
questions = [
    "how do I call off my visit?",
    "i want to cancel my appointment",
    "I wanna Cancel my class.",
    "My game is not working",
    "I will go for a walk",
]
result=ollama.embed(model="nomic-embed-text",input=questions)
vectors=result["embeddings"]

print("0 vs 1:",round(similarity(vectors[0],vectors[1]),4))
print("0 vs 2:",round(similarity(vectors[0],vectors[2]),4))
print("0 vs 3:",round(similarity(vectors[0],vectors[3]),4))
print("0 vs 4:",round(similarity(vectors[0],vectors[4]),4))