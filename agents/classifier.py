import json
from utils.config import CATEGORY_CONFIGS
from utils.model import call_model
from utils.prompts import classify_prompt


def classify_request(user_input: str) -> dict:
    categories = list(CATEGORY_CONFIGS.keys())
    prompt = classify_prompt(user_input, categories)
    result = call_model(prompt, max_tokens=150, temperature=0.1)
    try:
        return json.loads(result.strip())
    except json.JSONDecodeError:
        return {"category": "adventure", "reasoning": "default fallback"}
