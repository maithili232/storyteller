import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from dotenv import load_dotenv
load_dotenv()

from agents.validator import validate_request
from agents.classifier import classify_request
from agents.arc_planner import plan_story_arc
from agents.storyteller import generate_story
from agents.judge import judge_story
from utils.narrator import narrate_story
from utils.memory import save_story, save_preference

"""
Before submitting the assignment, describe here in a few sentences what you would have built next if you spent 2 more hours on this project:

The next step would be closing the full voice loop - capturing the child's story request through a microphone using OpenAI Whisper (speech-to-text), so the entire experience is voice-driven from start to finish with no typing required. 
I would also add visual storytelling: generating a scene illustration per story beat using DALL-E with prompts tuned for soft, child-friendly art styles (watercolor, storybook illustration), 
then displaying them in sequence as the narration plays, creating an animated picture-book experience. 
Also, replace story_history.json with an actual database that can store the history in memory as it makes it scalable.
"""

EXAMPLE_REQUEST = "A story about a girl named Alice and her best friend Bob, who happens to be a cat."


def main():
    print("\nWelcome to the Bedtime Story Generator!")
    print("=" * 42)

    while True:
        user_input = input("What kind of story do you want to hear? ").strip()
        if not user_input:
            user_input = EXAMPLE_REQUEST
            break
        check = validate_request(user_input)
        if check.get("valid", True):
            break
        reason = check.get("reason", "That doesn't seem like a children's story.")
        print(f"\n{reason} Please try again.\n")

    # Step 1: Classify
    print("\nAnalyzing your request...")
    classification = classify_request(user_input)
    category = classification.get("category", "adventure")
    print(f"Story type detected: {category.capitalize()}  ({classification.get('reasoning', '')})")

    # Step 2: Plan arc
    print("Planning story arc...")
    arc_plan = plan_story_arc(user_input, category)
    if arc_plan.get("title"):
        print(f"Title: \"{arc_plan['title']}\"")

    # Step 3: Generate + judge loop (max 3 auto-improvement passes)
    story = None
    critique = None
    for attempt in range(3):
        label = f"  (revision {attempt})" if attempt > 0 else ""
        print(f"Writing story{label}...")
        story = generate_story(user_input, category, arc_plan, critique=critique)

        print("Reviewing quality...")
        judgment = judge_story(story, category)
        score = judgment.get("overall_score", 8)

        if score >= 7:
            print(f"Quality score: {score}/10 — looks good!")
            break
        else:
            critique = judgment.get("critique", "")
            print(f"Quality score: {score}/10 — revising ({critique[:60]}...)")

    # Step 4: User feedback loop
    while True:
        print("\n" + "=" * 42)
        print(story)
        print("=" * 42)

        narrate = input("\nWould you like to hear the story narrated? (y/n): ").strip().lower()
        if narrate == "y":
            narrate_story(story, category)

        feedback = input(
            "\nWould you like any changes? (press Enter to finish, or describe what you'd like): "
        ).strip()

        if not feedback:
            save_story(arc_plan, category)
            print("\nSweet dreams! Goodnight! 🌙")
            break

        save_preference(feedback)
        print("\nUpdating the story...")
        story = generate_story(user_input, category, arc_plan, user_feedback=feedback)

        # One auto-improvement pass after user changes to ensure quality holds
        judgment = judge_story(story, category)
        if judgment.get("overall_score", 8) < 6:
            critique = judgment.get("critique", "")
            print("Polishing...")
            story = generate_story(
                user_input, category, arc_plan, critique=critique, user_feedback=feedback
            )


if __name__ == "__main__":
    main()
