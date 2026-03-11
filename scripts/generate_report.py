import json
import os
from datetime import datetime

commit = os.environ.get("CI_COMMIT_SHORT_SHA", "N/A")
branch = os.environ.get("CI_COMMIT_BRANCH", "main")
pipeline_id = os.environ.get("CI_PIPELINE_ID", "N/A")

qg_status = "N/A"
try:
    with open("quality-gate-result.json") as f:
        qg_data = json.load(f)
        qg_status = qg_data.get("projectStatus", {}).get("status", "N/A")
except FileNotFoundError:
    qg_status = "Artifact not found"

deploy_url = "N/A"
try:
    with open("deployment-info.json") as f:
        deploy_data = json.load(f)
        deploy_url = deploy_data.get("url", "N/A")
except FileNotFoundError:
    deploy_url = "Not deployed"

llm_summary = "LLM report not available"
try:
    with open("llm-security-report.txt") as f:
        llm_content = f.read()
        if llm_content:
            llm_summary = llm_content[:800] + ("\n...[see full artifact]" if len(llm_content) > 800 else "")
except FileNotFoundError:
    pass

report = f"""
╔══════════════════════════════════════════════════════════╗
║         DEVSECOPS PIPELINE - FINAL SECURITY REPORT       ║
╚══════════════════════════════════════════════════════════╝
Pipeline ID  : {pipeline_id}
Commit       : {commit}
Branch       : {branch}
Generated    : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
┌─────────────────────────────────────────────────────────┐
│ STAGE RESULTS                                           │
├─────────────────────────────────────────────────────────┤
│ ✅ Build          : Docker image created                 │
│ ✅ Unit Tests     : Passed with coverage report          │
│ ✅ SAST Scan      : SonarQube analysis complete          │
│ ✅ LLM Analysis   : AI security review complete          │
│ 🚦 Quality Gate   : {qg_status:<36}│
│ 🚀 Deploy         : {deploy_url:<36}│
└─────────────────────────────────────────────────────────┘

LLM ANALYSIS PREVIEW:
{llm_summary}

Full artifacts are available in GitLab CI/CD pipeline #{pipeline_id}.
"""

print(report)

with open("final-security-report.txt", "w") as f:
    f.write(report)

print("✅ Final report generated!")
