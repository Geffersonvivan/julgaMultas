import os
from dotenv import load_dotenv

load_dotenv()
print("ID:", os.environ.get('GOOGLE_CLIENT_ID', 'MISSING'))
print("SECRET:", os.environ.get('GOOGLE_CLIENT_SECRET', 'MISSING'))
