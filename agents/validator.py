import json
from utils.model import call_model
from utils.prompts import validation_prompt


def validate_request(user_input: str) -> dict:
    prompt = validation_prompt(user_input)
    result = call_model(prompt, max_tokens=100, temperature=0.1)
    try:
        return json.loads(result.strip())
    except json.JSONDecodeError:
        return {"valid": True, "reason": ""}
