import os
text = "Let users mint a 'second chance' badge that saves their check-in streak after a missed day, so one missed day brings them back instead of ending their run."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)

