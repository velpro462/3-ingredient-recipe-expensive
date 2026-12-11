import os

# One line, 159 chars: 3 ingredients (spaghetti, butter, Parmesan) + the
# elevating trick (browned butter, finished with flaky salt).
ENTRY = "Spaghetti, butter, Parmesan — brown the butter until it smells like hazelnuts, toss pasta in it, finish with flaky salt: a $30 plate from three pantry staples."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
