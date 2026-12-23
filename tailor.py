import os, sys, yaml
import google.generativeai as genai

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-2.5-flash")

with open("master_resume.yaml", "r") as f:
    master_yaml = f.read()

jd_text = os.environ["JOB_DESCRIPTION"]

prompt = f"""
You are an expert technical recruiter and resume strategist.
Adapt the candidate's YAML resume below to maximize ATS keyword match and shortlist probability for the target Job Description.

Rules:
1. Preserve exact valid RenderCV YAML syntax and keys. Output raw YAML only—no markdown fences.
2. Keep the candidate's real companies, dates, education, and core metrics intact, but aggressively reframe his summary, skill ordering, and project/internship bullet phrasing to mirror the exact terminology, tools, and responsibilities in the Job Description.
3. Select only the top 3 to 4 most relevant projects for this specific role type (e.g., prioritize FastAPI/SQL/React/Docker for SDE/Backend roles; Pandas/SQL/Power BI/SHAP for Data Analyst roles; RAG/MCP/LangChain/Agents for GenAI roles; PyTorch/YOLO/ONNX for ML/CV roles) so the rendered PDF fits strictly on 1 single page.
4. Keep bullet points sharp, action-driven, and packed with the JD's exact keywords.

JOB DESCRIPTION:
{jd_text}

MASTER YAML:
{master_yaml}
"""

for model_name in ["gemini-4-hydrogen", "gemini-3.8-flash"]:
    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(prompt)
        break
    except Exception:
        continue

clean_yaml = response.text.strip().removeprefix("```yaml").removesuffix("```").strip()

with open("tailored_resume.yaml", "w") as f:
    f.write(clean_yaml)
