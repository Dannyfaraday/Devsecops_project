import os
import json
from datetime import datetime
from openai import OpenAI

report = ""
error_message = None

# Initialize OpenRouter client
try:
    client = OpenAI(
        api_key=os.environ.get("OPENROUTER_API_KEY", ""),
        base_url="https://openrouter.ai/api/v1"
    )
except Exception as e:
    error_message = f"Client initialization failed: {str(e)}"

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
        code_content += f"\n\n### FILE: {f} ###\nFile not found."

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

# Run LLM analysis
if not error_message:
    try:
        response = client.chat.completions.create(
            model="anthropic/claude-3.5-sonnet",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300
        )
        report = response.choices[0].message.content
    except Exception as e:
        error_message = str(e)

# Fallback if LLM fails
if error_message:
    report = f"""
LLM Security Analysis could not run.

Reason:
{error_message}

Fallback:
Pipeline continues without LLM results.
Check OpenRouter credits or reduce token usage.
"""

# Save report
with open("llm-security-report.txt", "w") as f:
    f.write(report)

summary = {
    "timestamp": datetime.now().isoformat(),
    "status": "success" if not error_message else "fallback",
    "report": report
}

with open("llm-security-summary.json", "w") as f:
    json.dump(summary, f, indent=2)

print(report)
