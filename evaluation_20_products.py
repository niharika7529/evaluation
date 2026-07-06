import pandas as pd
import requests
import os
from dotenv import load_dotenv

# -----------------------------
# LOAD ENV VARIABLES
# -----------------------------
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

MODEL = "openai/gpt-4o-mini"

# -----------------------------
# IMPORT REFERENCE DATA
# -----------------------------
from reference_data import reference_data


# -----------------------------
# 🔹 OPTIONAL: REPLACE WITH YOUR REAL API
# -----------------------------
def get_generated_data(product):
    url = "http://127.0.0.1:8000/get-specs"

    params = {
        "product_name": product
    }

    try:
        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()

            # ✅ Extract specifications
            return data.get("specifications", {})

        else:
            print(f"❌ API Error for {product}: {response.status_code}")
            return {}

    except Exception as e:
        print(f"❌ Exception for {product}: {e}")
        return {}

# -----------------------------
# NORMALIZATION FUNCTION
# -----------------------------
def normalize(values):
    return set([
        str(v).lower()
        .replace(" ", "")
        .replace("liters", "l")
        .replace("litre", "l")
        .replace("watt", "w")
        .replace("watts", "w")
        .strip()
        for v in values
    ])


# -----------------------------
# LLM CALL
# -----------------------------
def call_llm(prompt):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0
    }

    response = requests.post(url, headers=headers, json=data)

    try:
        return response.json()["choices"][0]["message"]["content"]
    except:
        return ""


# -----------------------------
# SEMANTIC MATCH (WITH CACHE)
# -----------------------------
semantic_cache = {}

def semantic_match(val1, val2):
    key = (val1, val2)

    if key in semantic_cache:
        return semantic_cache[key]

    prompt = f"""
    Are these two values semantically the same?

    Value 1: {val1}
    Value 2: {val2}

    Answer only YES or NO.
    """

    try:
        response = call_llm(prompt)
        result = "yes" in response.lower()
        semantic_cache[key] = result
        return result
    except:
        return False


# -----------------------------
# EVALUATION FUNCTION
# -----------------------------
def evaluate_product(product, ref_specs, gen_specs):
    results = []
    spec_scores = []
    present_specs = 0

    for spec, ref_values in ref_specs.items():
        ref_set = normalize(ref_values)

        if spec in gen_specs:
            present_specs += 1

            gen_values = gen_specs[spec]
            gen_set = normalize(gen_values)

            exact_matches = set()
            semantic_matches = set()

            # 🔍 Match logic
            for g_raw in gen_values:
                g = str(g_raw).lower().strip()

                if g in ref_set:
                    exact_matches.add(g)
                else:
                    for r_raw in ref_values:
                        r = str(r_raw).lower().strip()

                        if semantic_match(g, r):
                            semantic_matches.add(g)
                            break

            # 🧮 Scoring
            total_matches = len(exact_matches) + (len(semantic_matches) * 0.8)
            score = total_matches / len(ref_set) if ref_set else 0

            # Missing values
            missing = ref_set - exact_matches

            spec_scores.append(score)

            results.append({
                "Product": product,
                "Spec": spec,
                "Expected Values": ", ".join(ref_values),
                "Generated Values": ", ".join(gen_values),
                "Exact Matches": ", ".join(exact_matches),
                "Semantic Matches": ", ".join(semantic_matches),
                "Missing Values": ", ".join(missing) if missing else "",
                "Score": round(score, 2)
            })

        else:
            results.append({
                "Product": product,
                "Spec": spec,
                "Expected Values": ", ".join(ref_values),
                "Generated Values": "",
                "Exact Matches": "",
                "Semantic Matches": "",
                "Missing Values": "ALL",
                "Score": 0
            })

    # 📊 Metrics
    spec_coverage = present_specs / len(ref_specs) if ref_specs else 0
    value_accuracy = sum(spec_scores) / len(spec_scores) if spec_scores else 0
    final_score = (spec_coverage * 0.5) + (value_accuracy * 0.5)

    return results, spec_coverage, value_accuracy, final_score


# -----------------------------
# MAIN EXECUTION
# -----------------------------
all_results = []
summary = []

generated_data = {}

# 🔹 Get generated data (API call)
for product in reference_data:
    generated_data[product] = get_generated_data(product)

# 🔹 Run evaluation
for product in reference_data:
    res, spec_cov, val_acc, final = evaluate_product(
        product,
        reference_data[product],
        generated_data.get(product, {})
    )

    all_results.extend(res)

    summary.append({
        "Product": product,
        "Spec Coverage (%)": round(spec_cov * 100, 2),
        "Value Accuracy (%)": round(val_acc * 100, 2),
        "Final Score (%)": round(final * 100, 2)
    })


# -----------------------------
# EXPORT TO EXCEL
# -----------------------------
df_details = pd.DataFrame(all_results)
df_summary = pd.DataFrame(summary)

with pd.ExcelWriter("evaluation_20_products.xlsx") as writer:
    df_details.to_excel(writer, sheet_name="Detailed", index=False)
    df_summary.to_excel(writer, sheet_name="Summary", index=False)

print("✅ Excel generated: evaluation_20_products.xlsx")