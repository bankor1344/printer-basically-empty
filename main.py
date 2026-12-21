import os

# Revised: added the shaken cartridge, punchline moved to the flight.
# Printer's first-person excuse, at most 160 characters, no quotes around it.
LINE = "I ate page 2 of your boarding pass because you shook my cyan cartridge in March and called me 'basically empty' — I waited for a flight to answer."

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
