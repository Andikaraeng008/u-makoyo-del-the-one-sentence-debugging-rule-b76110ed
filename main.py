"""Write the chosen debugging rule to /output/entry.txt."""

import os

ENTRY = "Before debugging logic, plant a deliberate crash on the suspect path; if it never fires, you are reading stale code, the wrong branch, or a dead route."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
