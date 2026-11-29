import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    sys.exit("OPENAI_API_KEY not found")

model = os.getenv("OPENAI_MODEL", "gpt-5-mini")

expr = input("Expression(example - 1+1): ")

client = OpenAI(api_key=api_key)
resp = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": f"What is the value of {expr}? Just give me the result—that's all."}
    ],
)

print(resp.choices[0].message.content.strip())
