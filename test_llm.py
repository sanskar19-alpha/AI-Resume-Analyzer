import os
from dotenv import load_dotenv
from google import genai
#load variables from env into system env
load_dotenv()

#initialize client 
client = genai.Client()

#send requests
response = client.models.generate_content(
    model = "gemini-2.5-flash",
    contents="explain what an api is in one simple sentence"
)

print(response.text)