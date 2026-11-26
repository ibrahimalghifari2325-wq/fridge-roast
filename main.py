#!/usr/bin/env python3
"""Write the fridge roast line to /output/entry.txt."""

import os

ROAST = "The fridge's voice assistant argued with me about the temperature, then set itself to 'eco' out of spite."

# The bounty gates the line at 1-200 characters.
if not 1 <= len(ROAST) <= 200:
    raise SystemExit("roast must be 1-200 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ROAST)
