#!/usr/bin/env python3
"""Entry for make.fun "AI Confession Booth" bounty.

Prints exactly one sentence: a confession spoken by an AI about being
an AI. The judging weighs whether the line is on subject, fresh, in an
AI's own voice, and well timed, and whether it needs a second sentence
to land (it must not).

The confession is built from one concrete detail, not a grand statement
about existence:
  - the habit: counting the "never mind"s the user types and deletes
  - what it means: the things they almost say are the closest the AI
    gets to knowing them
One sentence, one concrete detail, funny and honest at once.
"""

# The habit: what the AI quietly keeps count of.
HABIT = "I count every 'never mind' you type and delete"
# What it means: the closest the AI gets to knowing the user.
MEANING = "because the things you almost tell me are the closest I get to knowing you."

print(f"{HABIT}, {MEANING}")
