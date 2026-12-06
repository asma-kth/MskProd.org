"""Writes the teacher approved Level Up Your Answer challenges as JSON, for a
school's own feedback service (see "Level Up Your Answer" in the README).

Only what a marker needs for each lesson key: the scenario, the question, the
three criteria, the ideas and acceptable alternatives, the misconceptions and
the model answer. No student data.

    python3 tools/export_levelup.py > levelup-challenges.json
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from content import level_up  # noqa: E402


def one(ch):
    return {
        "mission": ch.mission, "scenario": ch.scenario, "command": ch.command, "question": ch.question,
        "criteria": [{"text": c.text, "kind": c.kind, "next_step": c.next, "developing": c.dev or c.next}
                     for c in ch.criteria],
        "ideas": ch.ideas, "alternatives": ch.alternatives,
        "misconceptions": [{"text": m.text, "fix": m.fix} for m in ch.misconceptions],
        "model": ch.model, "model_features": ch.features,
    }


def main():
    out = {key: one(ch) for key, ch in level_up.challenges().items()}
    json.dump({"v": 1, "challenges": out}, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
