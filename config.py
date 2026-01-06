from dotenv import load_dotenv
import os

load_dotenv()


TOKEN = os.getenv('BOT_TOKEN')
API_KEY = os.getenv('API_KEY')
PROXY_URL = os.getenv('PROXY_URL')