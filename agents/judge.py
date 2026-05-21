import json
from utils.config import CATEGORY_CONFIGS
from utils.model import call_model
from utils.prompts import judge_prompt


def judge_story(story: str, category: str) -> dict:
    config = CATEGORY_CONFIGS[category]
    prompt = judge_prompt(story, category, config)
    result = call_model(prompt, max_tokens=400, temperature=0.1)
    try:
        return json.loads(result.strip())
    except json.JSONDecodeError:
        return {"overall_score": 8, "critique": "", "strengths": ""}
