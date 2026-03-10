import os
import json
from datetime import datetime
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1"
)

files_to_scan = [
    "sample-app/app.py",
    "sample-app/requirements.txt",
    "sample-app/Dockerfile"
]

code_content = ""

for f in files_to_scan:
    try:
        with open(f, "r") as file:
            code_content += f"\n\n### FILE: {f} ###\n{file.read()}"
    except FileNotFoundError:
        pass

prompt = f"""
You are a senior application security engineer.

Analyze the following code for vulnerabilities.

Provide:
- vulnerability name
- severity
- explanation
- remediation
- overall risk score

Code:
{code_content}
"""

response = client.chat.completions.create(
    model="anthropic/claude-3.5-sonnet",
    messages=[{"role": "user", "content": prompt}],
    max_tokens=1200
)

report = response.choices[0].message.content

with open("llm-security-report.txt", "w") as f:
    f.write(report)

summary = {
    "timestamp": datetime.now().isoformat(),
    "report": report
}

with open("llm-security-summary.json", "w") as f:
    json.dump(summary, f, indent=2)

print(report)
