import os
import json
from datetime import datetime
from openai import OpenAI

report = ""
error_message = None

# Initialize client

try:
client = OpenAI(
api_key=os.environ.get("OPENROUTER_API_KEY", ""),
base_url="https://openrouter.ai/api/v1"
)
except Exception as e:
error_message = f"Failed to initialize OpenRouter client: {str(e)}"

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

* vulnerability name
* severity
* explanation
* remediation
* overall risk score

Code:
{code_content}
"""

# Try running the LLM analysis

if not error_message:
try:
response = client.chat.completions.create(
model="anthropic/claude-3.5-sonnet",
messages=[{"role": "user", "content": prompt}],
max_tokens=400
)
report = response.choices[0].message.content

```
except Exception as e:
    error_message = str(e)
```

# If the LLM failed, generate a fallback report

if error_message:
report = f"""
LLM Security Analysis could not be completed.

Reason:
{error_message}

Fallback Summary:

* LLM scan skipped due to API credit or connectivity issues.
* Pipeline continues to avoid CI failure.
* Please review OpenRouter credits or reduce token usage.

Files intended for analysis:
{files_to_scan}
"""

# Save text report

with open("llm-security-report.txt", "w") as f:
f.write(report)

# Save JSON summary

summary = {
"timestamp": datetime.now().isoformat(),
"status": "success" if not error_message else "fallback",
"report": report
}

with open("llm-security-summary.json", "w") as f:
json.dump(summary, f, indent=2)

print(report)
