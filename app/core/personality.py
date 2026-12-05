
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
CONFIG_DIR = BASE_DIR / "config"


class PersonalityEngine:

    def __init__(self):
        self.profile = self.load_config(
            "personality.json"
        )

        self.behavior = self.load_config(
            "behavior.json"
        )
        
        self.expressions = self.load_config(
            "expressions.json"
        )

    def load_config(self, filename):
        file_path = CONFIG_DIR / filename

        with file_path.open(
            "r", encoding="utf-8"
        ) as file:
            return json.load(file)

    def get_profile(self):
        return self.profile

    def get_traits(self):
        return self.profile["traits"]

    def get_modes(self):
        return self.behavior["modes"]

    def get_rules(self):
        return self.behavior["rules"]
    
    def get_expressions(self):
        return self.expressions

    def respond(self, message, mode=None):

        if mode is None:
            mode = self.profile["default_mode"]

        modes = self.get_modes()

        if mode not in modes:
            raise ValueError(
                f"Unknown communication mode: {mode}"
            )

        settings = modes[mode]

        return {
            "assistant": self.profile["name"],
            "user_message": message,
            "mode": mode,
            "tone": settings["tone"],
            "expression": settings["expression"],
            "response": settings["response"]
        }
