from utils.config import CATEGORY_CONFIGS
from utils.model import call_model
from utils.prompts import story_system_prompt, story_prompt
from utils.memory import get_preferences


def generate_story(
    user_input: str,
    category: str,
    arc_plan: dict,
    critique: str = None,
    user_feedback: str = None,
) -> str:
    config = CATEGORY_CONFIGS[category]
    preferences = get_preferences()
    system = story_system_prompt(category, config, preferences=preferences)
    prompt = story_prompt(user_input, arc_plan, critique=critique, user_feedback=user_feedback)
    return call_model(prompt, max_tokens=900, temperature=0.8, system_prompt=system)
