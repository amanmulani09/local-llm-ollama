import requests

class LocalLLM:
    def __init__(self, model:str="deepseek-r1:8b"):
        self.url = "http://localhost:11434/api/generate"
        self.model = model

    def generate(self, prompt:str):
        response = requests.post(self.url, json={
            "model": self.model,
            "prompt": prompt,
            "stream": False
        })
        return response.json()["response"]

llm = LocalLLM()

print(llm.generate("Explain Zustand vs Redux"))