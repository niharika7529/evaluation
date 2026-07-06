import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


# 🔹 Common LLM caller
def call_llm(model, prompt):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": model,
        "temperature": 0.4,
        "messages": [
            {
                "role": "system",
                "content": "You are an expert product specification generator for Indian marketplaces."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(OPENROUTER_URL, headers=headers, json=data)

    if response.status_code != 200:
        return f"ERROR: {response.text}"

    result = response.json()
    return result["choices"][0]["message"]["content"]


# 🧠 STEP 1: Generator (GPT-4o)
def generate_specs(product_name: str):
    prompt = f"""
You are an expert product specification generator for Indian B2B marketplaces like IndiaMART.

Your task is to generate COMPLETE, DETAILED, and MODERN product specifications.

Product: "{product_name}"

STRICT INSTRUCTIONS:

1.COVERAGE (VERY IMPORTANT)
-Include ALL critical specifications used in IndiaMART listings
-Include all modern and Indian market relevant specs
-Include technical + physical + commercial specs
-Do NOT miss important attributes
-Think like a seller filling ISQ (Important Specification Questions)

2.CATEGORY-AWARE LOGIC
-Identify product category (electronics, appliance, furniture, etc.)
-Include category-specific specs

3.UNIT CORRECTNESS (CRITICAL)
-Use correct measurement units:
-Weight → kg
-Volume → litres
-Power → watts
-Speed → RPM
-Do NOT mix units incorrectly

4.MODERN FEATURES (MANDATORY)
-Include latest features such as:
-Smart Connectivity (WiFi, App Control)
-Inverter Technology
-AI Features
-Eco Modes
-Digital Display
-Child Lock
-Noise Reduction

5.VALUES QUALITY
-Each specification must have MULTIPLE realistic possible values
-Values must reflect real Indian market options
-Avoid vague terms like "varies"

6.MANDATORY specifications (for ALL products):
- Brand (LG, Samsung, Whirlpool, IFB, Bosch etc.)

Output STRICT JSON:
{{
  "product": "{product_name}",
  "specifications": [
    {{
      "name": "Specification Name",
      "possible_values": ["value1", "value2"]
    }}
  ]
}}
"""
    return call_llm("openai/gpt-4o", prompt)


# 🔍 STEP 2: Refiner (Claude)
def refine_specs(raw_output: str):
    prompt = f"""
Improve the following product specifications JSON:

{raw_output}

Fix the following:
- Add missing important specifications
- Ensure correct units (kg vs litres etc.)
- Add modern/latest features
- Ensure Indian market relevance
- Remove duplicates
- Keep structure clean

Return ONLY raw JSON.
DO NOT include:
- explanations
- markdown (```json)
- extra text
"""
    return call_llm("anthropic/claude-3-haiku", prompt)


# 🚀 FINAL PIPELINE
def generate_final_specs(product_name: str):
    step1 = generate_specs(product_name)
    step2 = refine_specs(step1)

    return step2