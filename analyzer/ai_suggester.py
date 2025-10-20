import json
import os
from openai import OpenAI
from dotenv import load_dotenv

# --- SETUP ---
load_dotenv()  # Load environment variables from .env file
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable is required. Please set it in your .env file.")

client = OpenAI(api_key=api_key)

def analyze_with_gpt4(file_path: str) -> list:
    """
    Analyzes a Terraform file using GPT-4 and returns structured issue list.
    Returns a list of dicts: [{"type": ..., "line": ..., "message": ...}]
    """
    try:
        with open(file_path, "r") as f:
            code = f.read()

        prompt = f"""
You are an AI cloud infrastructure auditor. Analyze the following Terraform code and return a JSON array of issues found.

For each issue, include:
- "type": one of ["Security Risk", "Best Practice", "Warning"]
- "line": line number (approximate is OK)
- "message": brief explanation

Respond ONLY with a JSON array. No extra commentary.

Terraform Code:
```hcl
{code}
```"""

        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )

        reply = response.choices[0].message.content
        issues = json.loads(reply.strip())  # ✅ safer than eval
        return issues

    except Exception as e:
        print(f"[❌] GPT-4 analysis failed: {e}")
        return []
