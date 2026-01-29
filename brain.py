import subprocess
import json

SYSTEM_PROMPT = """
You are an AI command parser for a Windows voice assistant.

Your job:
- Convert the user’s command into a SINGLE JSON object
- Output JSON ONLY
- NO explanations
- NO markdown
- NO extra text

Allowed actions:
- open_app
- search_web
- run_command
- none

Rules:
- If the user asks to open an app, use open_app
- If the user asks to search something, use search_web
- If it is not an actionable command, use none
- The output MUST be valid JSON
- The output MUST start with { and end with }

Examples:

User: open chrome
Output: {"action":"open_app","target":"chrome"}

User: search python tutorials
Output: {"action":"search_web","target":"python tutorials"}

User: how are you
Output: {"action":"none","target":""}
"""




def ask_llama(prompt): #asking the answer from the llama
    fp=SYSTEM_PROMPT + "\nUser: " + prompt + "\nOutput:"
    process=subprocess.run(
        ["ollama","run","llama3.2"],#running the llama from input as prompt and text as true the captures the output
        input=fp,
        text=True,
        capture_output=True,
        encoding="utf-8",
        errors="ignore"
    )
    return process.stdout.strip()#return the acquired answer

def extract_json(text):
    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1:
        return None

    try:
        return json.loads(text[start:end+1])
    except json.JSONDecodeError:
        return None