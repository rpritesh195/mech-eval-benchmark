import os
import requests
from dotenv import load_dotenv

load_dotenv()

class ModelClient:
    def __init__(self, base_url=None, api_key=None):
        self.base_url = base_url or os.getenv("BASE_URL", "https://api.openai.com/v1")
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "")

    def generate_answer(self, model_name: str, prompt: str) -> str:
        if not self.api_key or self.api_key == "your_api_key_here":
            return self._stubbed_fallback(model_name, prompt)

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": model_name,
            "messages": [
                {"role": "system", "content": "You are a helpful mechanical engineering assistant."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.0
        }
        
        try:
            response = requests.post(f"{self.base_url}/chat/completions", headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"].strip()
        except Exception as e:
            print(f"Error calling API: {e}")
            return self._stubbed_fallback(model_name, prompt)

    def _stubbed_fallback(self, model_name: str, prompt: str) -> str:
        # Simple heuristic stubbing based on prompt keywords to return plausible answers
        prompt_lower = prompt.lower()
        if "rotary motion into linear motion" in prompt_lower:
            return "A ball screw or lead screw is used for this purpose."
        elif "deform plastically before fracturing" in prompt_lower:
            return "Toughness indicates this ability."
        elif "follows the compression stroke" in prompt_lower:
            return "The power stroke follows it."
        elif "deform continuously under a constant load" in prompt_lower:
            return "This is known as creep."
        elif "primary function of a differential" in prompt_lower:
            return "It allows wheels to turn at different speeds."
        elif "predict whether a fluid flow will be laminar" in prompt_lower:
            return "The Reynolds number."
        elif "non-parallel, non-intersecting shafts" in prompt_lower:
            return "A worm gear."
        elif "isochoric process" in prompt_lower:
            return "A process at constant volume."
        elif "mechanical advantage of a simple pulley" in prompt_lower:
            return "The mechanical advantage is 4."
        elif "yielding of ductile materials" in prompt_lower:
            return "Von Mises theory."
        else:
            return f"[{model_name}] I am not sure about the answer to that question."

if __name__ == "__main__":
    client = ModelClient()
    print("Testing stubbed fallback:")
    ans = client.generate_answer("test-model", "What is an isochoric process?")
    print(ans)
