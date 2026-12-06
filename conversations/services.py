import os
from groq import Groq

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# takes user msg - send to groq - get answer - return it
def generate_ai_response(user_message):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ],
        temperature=0.7,
        max_tokens=1024
    )

    return response.choices[0].message.content