import os
line = "He typed for so long I reheated my tea twice; the dots vanished, so apparently the answer was just suspense."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
