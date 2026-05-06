import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def call_ollama(prompt):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "mistral",
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        response.raise_for_status()
        data = response.json()

        return data.get("response", "No response from model")

    except Exception as e:
        return f"ERROR: Unable to connect to Ollama → {str(e)}"


def optimize_content(resume_text, jd, mode):
    if mode == "resume":
        instruction = "Convert into a clean, 1-page ATS-optimized resume."
    else:
        instruction = "Convert into a detailed multi-page CV."

    prompt = f"""
Optimize this resume for ATS.

Resume:
{resume_text}

Job:
{jd}

================ OUTPUT =================
Only return optimized resume content.
"""

    return call_ollama(prompt)