from google import genai

class LlmClient:
    def generate(self, prompt):
        GOOGLE_API_KEY = "" # 여기에 본인의 API 키를 넣으세요
        client = genai.Client(api_key=GOOGLE_API_KEY)
        responce = client.models.generate_content(
            model='gemma-4-31b-it',
            contents=prompt
        ) 
        return responce.text