from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "Hello, introduce yourself as QUEEN."
        }
    ]
)

print(response.choices[0].message.content)







# import os
# from groq import Groq
# from dotenv import load_dotenv

# load_dotenv()

# client = Groq(
#     api_key=os.getenv("GROQ_API_KEY")
# )

# models = client.models.list()

# for model in models.data:
#     print(model.id)
