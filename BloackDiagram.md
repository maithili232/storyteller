# System Architecture

## Block Diagram

```
USER INPUT
    │
    ▼
┌───────────┐  invalid
│ VALIDATOR │──────────► (re-prompt user)
└─────┬─────┘
      │ valid
      ▼
┌───────────┐
│CLASSIFIER │
└─────┬─────┘
      │ category
      ▼
┌──────────────────────────────────┐
│           ARC PLANNER            │
│  ◄── story_history.json          │
│  ◄── random seeds (config.py)    │
└───────────────┬──────────────────┘
                │ arc plan
                ▼
    ┌───────────────────────────────────────┐
    │      AUTO-IMPROVEMENT LOOP (max 3×)   │
    │                                       │
    │  ┌─────────────┐   ┌───────────────┐  │
    │  │ STORYTELLER │──►│     JUDGE     │  │
    │  │             │◄──│  scores 1–10  │  │
    │  └─────────────┘   └───────┬───────┘  │
    │    ▲ critique (score < 7)  │          │
    └────┴───────────────────────┼──────────┘
                                 │ score ≥ 7
                                 ▼
                        ┌─────────────────┐
                 ┌──────│  DISPLAY STORY  │◄──────────────┐
                 │      └────────┬────────┘               │
                 │               │                        │
              narrate?       feedback?                    │
                 │               │                        │
                 ▼        no ────┴──── yes                │
         ┌──────────────┐  │         │                    │
         │   NARRATOR   │  │         ▼                    │
         │  (TTS / MP3) │  │   ┌─────────────┐            │
         └──────────────┘  │   │ STORYTELLER │────────────┘
                           │   │  + JUDGE    │  (1 auto-polish pass)
                           │   └─────────────┘
                           ▼
                     ┌──────────────┐
                     │    MEMORY    │
                     │ save to JSON │
                     └──────┬───────┘
                            │
                           END
```

## Agent Responsibilities

The **Validator** takes the raw user request and returns a simple valid/invalid decision, acting as a gate that prevents inappropriate content from reaching the rest of the pipeline.

The **Classifier** takes the same request and maps it to one of seven categories — adventure, animals, fantasy, friendship, bedtime, mystery, or other — which determines the tone, arc template, and setting cues used by every downstream agent.

The **Arc Planner** receives the request, category, random seeds, and the last 5 stories from history, and produces a structured arc plan containing the title, characters, setting, and five story beats as JSON.

The **Storyteller** takes the arc plan and writes a complete 300–500 word story. It can also accept an optional critique from the judge or direct feedback from the user to drive revisions.

The **Judge** takes the finished story and its category and returns a score from 1–10 across five criteria — age-appropriateness, engagement, story arc clarity, language simplicity, and positive message — along with a short critique used to guide the next revision pass.

## Prompt Flow

Each agent has a dedicated prompt-builder in `prompts.py` that assembles a formatted string from runtime values. The arc planner prompt is the most complex — it injects category config, story arc beats, random seeds, and the last 5 stories from history all at once. Temperature is tuned per agent: `0.1` for Validator/Classifier/Judge (deterministic JSON), `0.5` for Arc Planner, `0.8` for Storyteller (creative output).
