from PIL import Image
from google import genai

client = genai.Client()

image = Image.open("tig.jpg")
response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[image, "describe the image"]
)
print(response.text)