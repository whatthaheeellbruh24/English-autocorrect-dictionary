import random, os

SOURCE = os.path.join(os.path.dirname(__file__), "words_alpha.txt")

OUTPUT = os.path.join(os.path.dirname(__file__), "en_us.txt")

MAX_ENTRIES = 100000

import io

if not os.path.exists(SOURCE):
    raise FileNotFoundError(f"Could not find words file at {SOURCE}")


with io.open(SOURCE, "r", encoding="utf-8", errors="ignore") as f:
    words = []
    for w in f:
        w = w.strip()
        if len(w) > 3 and w.isalpha():
            words.append(w.lower())

print(f"Loaded {len(words)} source words from {SOURCE}")


random.shuffle(words)

def typos(word):
    """Generatetypos for a given word"""
    variants = set()
    if len(word) > 4:

        i = random.randint(1, len(word) - 2)
        chars = list(word)
        chars[i], chars[i + 1] = chars[i + 1], chars[i]
        variants.add("".join(chars))
    if len(word) > 3:
        
        i = random.randint(0, len(word) - 1)
        variants.add(word[:i] + word[i + 1 :])
    
    i = random.randint(0, len(word) - 1)
    variants.add(word[:i] + word[i] + word[i] + word[i + 1 :])
    
    return {v.lower() for v in variants if v.lower() != word.lower()}

entries = []
for w in words:
    for t in typos(w):
        entries.append(f"{t}={w}")
        if len(entries) >= MAX_ENTRIES:
            break
    if len(entries) >= MAX_ENTRIES:
        break

with open(OUTPUT, "w", encoding="utf8") as f:
    f.write("\n".join(entries))

print(f"Generated {OUTPUT} with {len(entries)} entries from {len(words)} source words")
