# Bedtime Story Generator

A multi-agent pipeline that turns a free-text request into a high-quality bedtime story for children ages 5–10. It classifies the request, plans a story arc, writes and auto-improves the story using a judge loop, and can narrate it aloud via text-to-speech.

## Demo

```
Welcome to the Bedtime Story Generator!
==========================================
What kind of story do you want to hear? A story about a girl named Alice and her best friend Bob, who happens to be a cat.

Analyzing your request...
Story type detected: Animals  (The request features a child and an animal companion as main characters)
Planning story arc...
Title: "Alice and Bob's Rainy Day Rescue"
Writing story...
Reviewing quality...
Quality score: 8/10 — looks good!

==========================================
Alice loved rainy days...
==========================================

Would you like to hear the story narrated? (y/n): y
Would you like any changes? (press Enter to finish, or describe what you'd like): make it funnier
```

## Features

- **5-agent pipeline**: Validator → Classifier → Arc Planner → Storyteller → Judge
- **Auto-improvement loop**: story is revised up to 3 times until it scores ≥ 7/10
- **7 story categories**: adventure, animals, fantasy, friendship, bedtime, mystery, other — each with a tailored tone, themes, and arc template
- **Variety via seeds**: random protagonist archetype, inciting incident, and setting flavor are injected each run (216 combinations per category)
- **Long-term memory**: past story metadata is saved to `story_history.json` so titles, characters, and settings are never repeated
- **User preference persistence**: feedback you give carries over to future sessions automatically
- **Voice narration**: stories are read aloud via OpenAI TTS with a category-matched voice

## Requirements

- Python 3.8+
- An [OpenAI API key](https://platform.openai.com/api-keys)

## Setup

1. **Clone the repo**

   ```bash
   git clone <repo-url>
   cd <repo-folder>
   ```

2. **Install dependencies**

   ```bash
   pip install openai python-dotenv
   ```

3. **Add your API key**

   Create a `.env` file in the project root:

   ```
   OPENAI_API_KEY=sk-...
   ```

4. **Run**

   ```bash
   python main.py
   ```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full block diagram and prompt flow.

## How It Works

```
User input
    │
    ▼
┌─────────────┐     invalid
│  Validator  │ ──────────────► Prompt user to rephrase
└─────────────┘
    │ valid
    ▼
┌─────────────┐
│  Classifier │  Maps request to one of 7 categories
└─────────────┘
    │
    ▼
┌─────────────┐  Random seeds + story history injected
│ Arc Planner │  Outputs: title, characters, setting,beats
└─────────────┘
    │
    ▼
┌─────────────┐ ◄── critique (if score < 7)
│ Storyteller │  300–500 words,1st–2nd grade level
└─────────────┘
    │
    ▼
┌─────────────┐
│    Judge    │  Scores 1–10 on 5 criteria; up to 3 times
└─────────────┘
    │ score ≥ 7
    ▼
 Display story → (optional) Narrate → User feedback loop
```

### Story Categories

| Category   | Arc             | Tone                        | TTS Voice |
|------------|-----------------|---------------------------  |-----------|
| adventure  | Hero's Journey  | Exciting and brave          | onyx      |
| animals    | Three Act       | Warm and playful            | nova      |
| fantasy    | Hero's Journey  | Magical and whimsical       | shimmer   |
| friendship | Three Act       | Heartwarming and relatable  | nova      |
| bedtime    | Wind Down       | Calm, gentle, and soothing  | nova      |
| mystery    | Three Act       | Curious and suspenseful     | fable     |
| other      | Three Act       | Warm and engaging           | nova      |

## File Structure

```
main.py              — orchestrator: runs the interactive loop
story_history.json   — auto-created; persists past stories + user preferences
agents/
  validator.py       — rejects inappropriate requests
  classifier.py      — maps input to a story category
  arc_planner.py     — builds story skeleton (title, characters, beats)
  storyteller.py     — writes the full story; applies judge critique and user feedback
  judge.py           — scores the story across 5 criteria
utils/
  config.py          — category configs, story arcs, TTS voices, seed lists
  model.py           — single OpenAI chat wrapper used by all agents
  prompts.py         — prompt-builder functions, one per agent
  memory.py          — load/save story_history.json; preference persistence
  narrator.py        — TTS via OpenAI audio API, plays via OS default player
```

## Persistence

`story_history.json` is created automatically after the first session. It stores:

- **Per-category story metadata** (title, characters, setting, lesson) — used by the Arc Planner to avoid repeating past stories. Keeps the last 10 per category.
- **`_preferences`** — feedback strings the user typed during past sessions. Injected into the storyteller's system prompt on every future run so preferences like "make it funnier" apply automatically. Capped at 10 entries. To reset, delete the `_preferences` key from the file.

## Notes

- The model is fixed at `gpt-3.5-turbo` per the assignment spec.
- Voice narration requires a working audio player on your OS. The MP3 is saved as `story_narration.mp3` in the project root.
- On the very first run, `story_history.json` does not exist — this is fine. It is created automatically when you exit.
