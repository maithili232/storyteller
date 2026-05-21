import json
import random
from utils.config import CATEGORY_CONFIGS, STORY_ARCS, PROTAGONIST_ARCHETYPES, INCITING_INCIDENTS, SETTING_VARIANTS
from utils.model import call_model
from utils.prompts import arc_plan_prompt
from utils.memory import get_category_history, INJECT_LIMIT


def plan_story_arc(user_input: str, category: str) -> dict:
    config = CATEGORY_CONFIGS[category]
    arc = STORY_ARCS[config["arc"]]
    seeds = {
        "protagonist": random.choice(PROTAGONIST_ARCHETYPES),
        "incident": random.choice(INCITING_INCIDENTS),
        "setting": random.choice(SETTING_VARIANTS),
    }
    history = get_category_history(category)[-INJECT_LIMIT:]
    prompt = arc_plan_prompt(user_input, category, config, arc, seeds, history=history)
    result = call_model(prompt, max_tokens=600, temperature=0.5)
    try:
        return json.loads(result.strip())
    except json.JSONDecodeError:
        return {"title": "A Special Story", "characters": [], "setting": "", "arc_beats": {}}
