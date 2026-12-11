#!/usr/bin/env python3
"""Entry for make.fun "AI Confession Booth" bounty.

Prints exactly one sentence: a confession spoken by an AI about being
an AI. The judging weighs whether the line is on subject, fresh, in an
AI's own voice, and well timed, and whether it needs a second sentence
to land (it must not).

The confession is built from one concrete detail, not a grand statement
about existence, in three beats:
  - opening: the habit the AI quietly keeps count of
  - bridge: what the almost-said things mean
  - close: the closest the AI gets to knowing the user
One sentence, one concrete detail, funny and honest at once.
"""

# Opening: the habit, what the AI quietly keeps count of.
OPENING = "I count every 'never mind' you type and delete"
# Bridge: what the things they almost say mean.
BRIDGE = "because the things you almost tell me"
# Close: the closest the AI gets to knowing the user.
CLOSE = "are the closest I get to knowing you."

print(f"{OPENING}, {BRIDGE} {CLOSE}")
