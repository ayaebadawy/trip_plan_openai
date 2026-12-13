import os
from openai import OpenAI

# Define the model to use
model = "gpt-4o-mini"

# Instentiate the client
client = OpenAI()

# Define system role
system_message = [{"role": "system",
                  "content": "This is a chatbot that helps with a trip plan; the tone should be friendly and concise, the answer to each user input should be on a new line"}]

# One-shot prompt
conversation = [{"role": "user", 
               "content": "What is the best street in Paris?"},
               {"role": "assistant", 
               "content": "If I had to choose just one, I'd say Rue Montorgueil in the 2nd arrondissement. It's one of the best streets for experiencing the real Paris."}]

# User input
questions = ["How far away is the Louvre from the Eiffel Tower (in miles) if you are driving?",
            "Where is the Arc de Triomphe?",
            "What are the must-see artworks at the Louvre Museum?"]

# Multi-turn conversation
for q in questions: 
    input_dict = {"role": "user", "content": q}
    conversation.append(input_dict)
    
    response = client.chat.completions.create(
    model= model,
    messages= system_message + conversation,
    temperature=0.0,
    max_completion_tokens=100
    )
    
    response = response.choices[0].message.content
    print(response)
    response_dict = {"role": "assistant", "content": response }
    conversation.append(response_dict)