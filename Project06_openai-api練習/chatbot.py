import os
import base64
from openai import OpenAI
from dotenv import load_dotenv

# 載入 .env 檔案中的環境變數
load_dotenv()

client = OpenAI(
    api_key = os.getenv("OPENAI_API_KEY")
)


messages = [
    {"role": "system", "content": "You are a jetbot car."},
    {"role": "user", "content": "Hello!"}
]

model = "gpt-4o-mini"

completion = client.chat.completions.create(
  model=model,
  messages=messages
)

while True:
    user_input = input("User: ")
    messages.append({"role": "user", "content": user_input})

    completion = client.chat.completions.create(
        model=model,
        messages=messages
    )

    assistant_response = completion.choices[0].message.content
    print(f"Assistant: {assistant_response}")

    messages.append({"role": "assistant", "content": assistant_response})