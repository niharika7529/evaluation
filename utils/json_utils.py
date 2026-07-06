import json
import re

def extract_json(text: str):
    """
    Extract valid JSON from LLM output
    Handles:
    - Extra text
    - Markdown ```json blocks
    - Broken formatting
    """

    try:
        # Case 1: Direct JSON
        return json.loads(text)
    except:
        pass

    # Case 2: JSON inside markdown
    match = re.search(r"```json(.*?)```", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1).strip())
        except:
            pass

    # Case 3: Find first { ... }
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except:
            pass

    raise ValueError("Invalid JSON from LLM")