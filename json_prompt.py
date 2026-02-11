from openai import OpenAI
import json

client = OpenAI()

prompt = """
Give output strictly in JSON format:

{
 "title": "",
 "summary": "",
 "tags": []
}

Topic: Applications of AI in healthcare
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}]
)

output = response.choices[0].message.content
print(output)

try:
    parsed = json.loads(output)
    print("Valid JSON:", parsed)
except:
    print("Output was not valid JSON")
