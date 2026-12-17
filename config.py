from dotenv import load_dotenv
import os
load_dotenv()
Api_key = os.getenv('API_KEY')
MODEL = 'gpt-5.4-mini'
CONVERSATION_MESSAGES = 4
SUMMARY_LIMIT = 6

