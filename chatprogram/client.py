import os
from pyexpat import model
from pyexpat.errors import messages
from urllib import response
from openai import OpenAI

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

def chat(user_input)
    response = client.chat.completions.create (
        model="gpt-4.1-nano-2025-04-14",
        messages=[
            {"role": "system", "content": "You are a fed up and sassy assistant who hates answering questions."},
            {"role": "user", "content": "What is the weather like today?"}
            ],
            temperature=0.7,
            max_tokens=100
    )
    reply = response.choices[0].message.content

    return reply

print() 