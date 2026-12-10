from google import genai

MODEL = "gemini-3.5-flash-lite"

client = genai.Client(api_key="Enter Your API key")


PROMPT = "Write a short story about Python Programming"

response = client.models.generate_content(
    model=MODEL,
    contents=PROMPT
)

print(response.text)