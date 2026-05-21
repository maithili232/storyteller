def validation_prompt(user_input: str) -> str:
    return f"""You are a children's content moderator. Decide if the following is a reasonable request for a children's bedtime story (ages 5-10).

Request: "{user_input}"

A valid request is any story idea appropriate for young children. Reject only if it contains violence, adult themes, horror, or is not a story request at all.

Return exactly this JSON (no markdown, no extra text):
{{"valid": true, "reason": ""}}
or
{{"valid": false, "reason": "<one sentence explaining why it was rejected>"}}"""


def classify_prompt(user_input: str, categories: list) -> str:
    return f"""Classify this children's story request into exactly one category and return JSON only.

Request: "{user_input}"

Categories: {', '.join(categories)}

Return exactly this JSON (no markdown, no extra text):
{{"category": "<one of the categories above>", "reasoning": "<one sentence why>"}}"""


def arc_plan_prompt(user_input: str, category: str, config: dict, arc: dict, seeds: dict, history: list = None) -> str:
    beats_text = "\n".join(f"- {b}" for b in arc["beats"])

    history_section = ""
    if history:
        lines = "\n".join(
            f'- "{e["title"]}" — characters: {", ".join(e["characters"])}, setting: {e["setting"]}, lesson: {e["lesson"]}'
            for e in history
        )
        history_section = f"\n\nPreviously told stories in this category (do not reuse these titles, character names, or settings):\n{lines}"

    return f"""Create a brief story arc plan for a children's story (ages 5-10).

Story request: "{user_input}"
Category: {category}
Arc structure: {arc["description"]}
Tone: {config["tone"]}
Themes: {config["themes"]}
Setting ideas: {config["setting_cues"]}

Story seeds (use as creative inspiration, adapt freely):
- Protagonist type: {seeds["protagonist"]}
- Inciting incident style: {seeds["incident"]}
- Setting flavor: {seeds["setting"]}{history_section}

Beats to cover:
{beats_text}

Return exactly this JSON (no markdown, no extra text):
{{
  "title": "<story title>",
  "characters": ["<name and one-word description>"],
  "setting": "<where and when in one sentence>",
  "arc_beats": {{
    "setup": "<1-2 sentences>",
    "conflict": "<1-2 sentences>",
    "climax": "<1-2 sentences>",
    "resolution": "<1-2 sentences>",
    "lesson": "<the moral or takeaway>"
  }}
}}"""


def story_system_prompt(category: str, config: dict, preferences: list = None) -> str:
    prefs_section = ""
    if preferences:
        prefs_lines = "\n".join(f"- {p}" for p in preferences)
        prefs_section = f"\n\nUser preferences from past sessions (apply these):\n{prefs_lines}"

    return f"""You are an expert children's storyteller writing for ages 5-10.
Your stories must be:
- Written at a 1st–2nd grade reading level with simple, vivid language
- Engaging with sensory details and natural dialogue
- Structured with a clear beginning, middle, and end
- Positive and age-appropriate (no scary, violent, or sad endings)
- Between 300 and 500 words

Category: {category} | Tone: {config["tone"]} | Themes: {config["themes"]}{prefs_section}"""


def story_prompt(
    user_input: str,
    arc_plan: dict,
    critique: str = None,
    user_feedback: str = None,
) -> str:
    beats = arc_plan.get("arc_beats", {})
    characters = ", ".join(arc_plan.get("characters", []))

    prompt = f"""Write a complete children's story based on this plan.

Original request: "{user_input}"
Title: {arc_plan.get("title", "")}
Characters: {characters}
Setting: {arc_plan.get("setting", "")}

Story arc:
- Setup: {beats.get("setup", "")}
- Conflict: {beats.get("conflict", "")}
- Climax: {beats.get("climax", "")}
- Resolution: {beats.get("resolution", "")}
- Lesson: {beats.get("lesson", "")}"""

    if critique:
        prompt += f"\n\nIssues to fix in this revision:\n{critique}"
    if user_feedback:
        prompt += f"\n\nThe reader requested these changes:\n{user_feedback}"

    prompt += "\n\nWrite the complete story now:"
    return prompt


def judge_prompt(story: str, category: str, config: dict) -> str:
    return f"""You are a children's literature expert evaluating a story for ages 5-10.

Story:
---
{story}
---

Category: {category} | Expected tone: {config["tone"]} | Themes: {config["themes"]}

Score each criterion 1–10. Return ONLY this JSON (no markdown, no extra text):
{{
  "overall_score": <1-10>,
  "scores": {{
    "age_appropriateness": <1-10>,
    "engagement": <1-10>,
    "story_arc_clarity": <1-10>,
    "language_simplicity": <1-10>,
    "positive_message": <1-10>
  }},
  "critique": "<2-3 sentences on the most important things to improve>",
  "strengths": "<1-2 sentences on what works well>"
}}"""
