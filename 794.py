from collections import Counter
word_counts = Counter()

with open("input.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.lower()
        words = line.split()
        word_counts.update(words)

with open("output.txt", "w", encoding="utf-8") as f:
    for word, count in word_counts.items():
        f.write(f"{word} {count}\n")
        