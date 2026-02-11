from pypdf import PdfReader
from openai import OpenAI

client = OpenAI()

reader = PdfReader("data/sample.pdf")
text = ""

for page in reader.pages:
    text += page.extract_text()

prompt = f"""
Convert the following content into clean structured notes with headings and bullet points:

{text[:4000]}
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}]
)

print(response.choices[0].message.content)
