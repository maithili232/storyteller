CATEGORY_CONFIGS = {
    "adventure": {
        "arc": "heroes_journey",
        "tone": "exciting and brave",
        "themes": "courage, discovery, problem-solving",
        "setting_cues": "forests, mountains, oceans, castles",
    },
    "animals": {
        "arc": "three_act",
        "tone": "warm and playful",
        "themes": "friendship, kindness, nature",
        "setting_cues": "farms, jungles, ponds, cozy burrows",
    },
    "fantasy": {
        "arc": "heroes_journey",
        "tone": "magical and whimsical",
        "themes": "imagination, good vs evil, wonder",
        "setting_cues": "enchanted kingdoms, talking creatures, magical objects",
    },
    "friendship": {
        "arc": "three_act",
        "tone": "heartwarming and relatable",
        "themes": "teamwork, sharing, making up after arguments",
        "setting_cues": "school, playground, neighborhood, home",
    },
    "bedtime": {
        "arc": "wind_down",
        "tone": "calm, gentle, and soothing",
        "themes": "rest, safety, love, peaceful endings",
        "setting_cues": "cozy beds, quiet nights, moonlight, stars",
    },
    "mystery": {
        "arc": "three_act",
        "tone": "curious and suspenseful (age-appropriate)",
        "themes": "curiosity, observation, teamwork to solve puzzles",
        "setting_cues": "backyards, libraries, attics, small towns",
    },
    "other": {
        "arc": "three_act",
        "tone": "warm and engaging",
        "themes": "creativity, curiosity, kindness",
        "setting_cues": "anywhere imaginative",
    },
}

STORY_ARCS = {
    "three_act": {
        "description": "Setup → Conflict → Resolution",
        "beats": [
            "Introduce the main character and their world",
            "A problem or challenge appears",
            "The character tries to solve it, faces a small setback",
            "The character succeeds through cleverness or kindness",
            "Happy ending with a lesson learned",
        ],
    },
    "heroes_journey": {
        "description": "Normal World → Call to Adventure → Challenge → Triumph → Return",
        "beats": [
            "The hero's normal, comfortable life",
            "Something calls them to go on an adventure",
            "They face challenges and meet helpful friends",
            "They overcome the main obstacle with courage",
            "They return home changed and celebrated",
        ],
    },
    "wind_down": {
        "description": "Peaceful Setup → Gentle Problem → Cozy Resolution → Sleep",
        "beats": [
            "A peaceful, familiar world at evening time",
            "A small, gentle question or challenge arises",
            "Friends or family help solve it with kindness",
            "Everything feels calm and safe",
            "The character drifts off to sleep contentedly",
        ],
    },
}

CATEGORY_VOICES = {
    "bedtime": "nova",
    "friendship": "nova",
    "animals": "nova",
    "fantasy": "shimmer",
    "adventure": "onyx",
    "mystery": "fable",
    "other": "nova",
}

PROTAGONIST_ARCHETYPES = [
    "a shy but secretly brave child",
    "a curious inventor who loves to tinker",
    "a reluctant hero who just wants a quiet day",
    "a kind-hearted kid with a big imagination",
    "a determined problem-solver who never gives up",
    "a dreamy wanderer who notices things others miss",
]

INCITING_INCIDENTS = [
    "discovers something unexpected in a familiar place",
    "receives a mysterious message or gift",
    "makes a small mistake that snowballs into a big adventure",
    "meets a stranger who needs help",
    "wakes up to find something has changed overnight",
    "makes a wish that comes true in an unexpected way",
]

SETTING_VARIANTS = [
    "at the edge of a small town where the forest begins",
    "in a bustling city neighborhood full of colorful shops",
    "on a quiet farm at the start of harvest season",
    "in a cozy house on a rainy afternoon",
    "at school on the last day before summer",
    "in a seaside village where everyone knows each other",
]
