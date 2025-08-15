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
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello!"}
]

model = "gpt-4o-mini"

completion = client.chat.completions.create(
  model=model,
  messages=messages
)

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")
    
while True:
    user_input = input("User: ")
    base64_image = encode_image("xy_111_112_4c6ec36e-bf4e-11ef-a7ff-983b8fb3c748.jpg")
    messages.append({
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "請描述這張圖片。"},  # 這裡可以自訂提示
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            }
                        }
                    ]
                })

    completion = client.chat.completions.create(
        model=model,
        messages=messages
    )

    assistant_response = completion.choices[0].message.content
    print(f"Assistant: {assistant_response}")

    messages.append({"role": "assistant", "content": assistant_response})