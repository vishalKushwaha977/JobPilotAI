from tools.pdf_reader import PDFReader
from llm.ollama_client import OllamaClient


class ResumeAgent:

    def __init__(self):
        self.llm = OllamaClient()

    def analyze(self):

        resume = PDFReader.read("data/resume.pdf")

        with open("prompts/resume_prompt.txt", "r", encoding="utf-8") as file:
            prompt = file.read()

        prompt = prompt.replace("{resume}", resume)

        result = self.llm.ask(prompt)

        return result