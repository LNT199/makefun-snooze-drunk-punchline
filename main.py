entry = "Five more minutes: drunk me set you for 6 a.m. as a joke, and I refuse to be his punchline."

print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
except OSError:
    pass
