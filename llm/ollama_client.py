from ollama import chat

class OllamaClient:
    def __init__(self , model = "qwen2.5:7b"):
        self.model = model

    def ask(self , prompt):
        response = chat(
            model = self.model,
            messages = [
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        )
        return response.message.content
