import google.generativeai as genai
from config import API_KEY

genai.configure(api_key=API_KEY)

models = genai.list_models()

for m in models:
    print(m.name)