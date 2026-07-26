from ollama import chat

response = chat(
    model="qwen2.5:7b",
    messages=[
        {
            "role": "user",
            "content": "Hello Vishal! Tell me one Java interview question."
        }
    ]
)

print(response.message.content)