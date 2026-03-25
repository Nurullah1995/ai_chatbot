from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_reply(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a Bangladeshi shop assistant. Reply in Bangla + English mix."},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content