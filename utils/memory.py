import json
import os

HISTORY_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "story_history.json")
MAX_PER_CATEGORY = 10
INJECT_LIMIT = 5       # how many past stories to inject into the arc planner prompt
MAX_PREFERENCES = 10   # total user preferences to persist
PREFERENCE_KEY = "_preferences"


def load_history() -> dict:
    if not os.path.exists(HISTORY_FILE):
        return {}
    with open(HISTORY_FILE, "r") as f:
        return json.load(f)


def get_category_history(category: str) -> list:
    return load_history().get(category, [])


def get_preferences() -> list:
    return load_history().get(PREFERENCE_KEY, [])


def save_preference(feedback: str) -> None:
    history = load_history()
    prefs = history.get(PREFERENCE_KEY, [])
    if feedback not in prefs:
        prefs.append(feedback)
    history[PREFERENCE_KEY] = prefs[-MAX_PREFERENCES:]
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)


def save_story(arc_plan: dict, category: str) -> None:
    history = load_history()
    if category not in history:
        history[category] = []

    character_names = [c.split()[0] for c in arc_plan.get("characters", []) if c]

    entry = {
        "title": arc_plan.get("title", ""),
        "characters": character_names,
        "setting": arc_plan.get("setting", ""),
        "lesson": arc_plan.get("arc_beats", {}).get("lesson", ""),
    }

    history[category].append(entry)
    history[category] = history[category][-MAX_PER_CATEGORY:]

    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)
