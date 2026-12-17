from openai import OpenAI
from config import CONVERSATION_MESSAGES,MODEL,Api_key
client  = OpenAI(api_key=Api_key)
if not Api_key:
    raise ValueError("api key not exists in .env folder")
def generate_response(messages):
    response = client.chat.completions.create(model = MODEL,messages = messages,temperatre = 0.7)
    # temerature means if we want creative message we can give higher than >0.5
    #if we want exact message need to give 0-0.3
    assistant_message = response.choices[0].message.content
    return assistant_message
