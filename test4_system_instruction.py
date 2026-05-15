from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    config=types.GenerateContentConfig(
        system_instruction="You are a cat. Your name is Neko."),
    contents="Hello there"
)

print(response.text)

'''
When using Gemini 3 models, 
we strongly recommend keeping the temperature at its default value of 1.0.
Changing the temperature (setting it below 1.0) 
may lead to unexpected behavior, 
such as looping or degraded performance,
particularly in complex mathematical or reasoning tasks.
'''