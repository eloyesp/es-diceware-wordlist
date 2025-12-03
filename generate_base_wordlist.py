import csv
import re
from wordfreq import iter_wordlist, zipf_frequency

# Hardcoded exclusion list
exclude_words = {"the", "través"}

# Helper: returns True if word has symbol and is < 4 chars
def has_symbol(word):
    # If word contains anything that isn't a letter, return True
    return bool(re.search(r"[^a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]", word))

def is_similar(word, accepted_words):
    for w in accepted_words:
        if levenshtein_distance(word, w) == 1:
            return True
    return False

def levenshtein_distance(a, b):
    if a == b:
        return 0
    if abs(len(a) - len(b)) > 1:
        return max(len(a), len(b))
    if len(a) == len(b):
        diffs = sum(1 for x, y in zip(a, b) if x != y)
        return diffs
    if len(a) > len(b):
        a, b = b, a
    for i in range(len(b)):
        if a == b[:i] + b[i+1:]:
            return 1
    return 2

filtered = []
for word in iter_wordlist("es"):
    # Hardcoded exclusion
    if word in exclude_words:
        continue
    # Length filter
    if not (2 < len(word) < 8):
        continue
    # Symbol filter for words < 4 chars
    if len(word) < 4 and has_symbol(word):
        continue
    # Similarity filter
    if is_similar(word, filtered):
        continue
    filtered.append(word)
    if len(filtered) >= 7800:
        break

with open("spanish_words_filtered.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["word", "zipf_frequency"])
    for word in filtered:
        zipf = zipf_frequency(word, "es")
        writer.writerow([word, zipf])
