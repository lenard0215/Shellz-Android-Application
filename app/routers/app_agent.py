import os
from google import genai
from google.genai import types
from ..config import settings

client = genai.Client(api_key=settings.gemini_ai_api_key)

message = [{"role":"system", "content":"You are a personal assistant"},
           {"role":"user", "content":"What is on my calender today?"}]

contents = types.Content(
  #  {"role":"system", "content":"You are a personal assistant"},
            role= 'user',
            parts= [types.Part.from_text(text='Write a one-sentence story about a robot')]


)

config = types.GenerateContentConfig(
    temperature=1.2,
    max_output_tokens=1000 )
"""def execute_llmCall():

    response = client.models.generate_content(
    model='gemini-3.6-flash',
    contents=contents
      ) 

    print(f"{response.text} at {response.create_time}")"""