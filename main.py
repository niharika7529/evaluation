from fastapi import FastAPI, Query
from llm_service import generate_final_specs
from utils.json_utils import extract_json

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Multi-Model LLM Spec API Running 🚀"}


# ✅ Validation function
def validate_output(data):
    if not isinstance(data, dict):
        return False

    if "product" not in data or "specifications" not in data:
        return False

    if not isinstance(data["specifications"], list):
        return False

    for spec in data["specifications"]:
        if "name" not in spec or "possible_values" not in spec:
            return False

    return True


@app.get("/get-specs")
def get_specs(product: str = Query(...)):
    raw_output = generate_final_specs(product)

    # 🔴 Handle API/model errors
    if raw_output.startswith("ERROR"):
        return {
            "status": "error",
            "message": raw_output
        }

    try:
        cleaned_output = extract_json(raw_output)

        # ✅ Validate structure
        if not validate_output(cleaned_output):
            raise ValueError("Invalid structure in JSON")

        return {
            "status": "success",
            "data": cleaned_output
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "raw_output": raw_output
        }