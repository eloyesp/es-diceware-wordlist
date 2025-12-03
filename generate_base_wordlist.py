import csv
import re
from wordfreq import iter_wordlist, zipf_frequency

exclude_words = {
    "the", "través", "los", "las", "más", "sin", "sino", "ley", "cuyo", "claro", "aaah", "kwh"
}

def has_symbol(word):
    return bool(re.search(r"[^a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]", word))

def levenshtein_distance(a, b):
    if a == b:
        return 0
    if abs(len(a) - len(b)) > 1:
        return max(len(a), len(b))
    if len(a) == len(b):
        return sum(1 for x, y in zip(a, b) if x != y)
    if len(a) > len(b):
        a, b = b, a
    for i in range(len(b)):
        if a == b[:i] + b[i+1:]:
            return 1
    return 2

def is_transpose(a, b):
    if len(a) != len(b):
        return False
    for i in range(len(a) - 1):
        # All letters same except for a single pair of swapped neighbors
        if (
            a[i] != b[i]
            and a[i+1] != b[i+1]
            and a[i] == b[i+1]
            and a[i+1] == b[i]
            and a[:i] == b[:i]
            and a[i+2:] == b[i+2:]
        ):
            return True
    return False

filtered = []
skipped_similarity = []

for word in iter_wordlist("es"):
    if word in exclude_words:
        continue
    if word.endswith("th") or word.endswith("ht"):
        continue
    if not (2 < len(word) < 8):
        continue
    if len(word) < 4 and has_symbol(word):
        continue
    if '0' in word:
        continue

    # Enhanced similarity check — distance 1 (insertion/substitution), OR transposition
    similar_found = False
    for w in filtered:
        if levenshtein_distance(word, w) == 1 or is_transpose(word, w):
            skipped_similarity.append((word, w))
            similar_found = True
            break
    if similar_found:
        continue

    filtered.append(word)
    if len(filtered) >= 7800:
        break

# Main CSV (by frequency)
with open("spanish_words_filtered.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["word", "zipf_frequency"])
    for word in filtered:
        writer.writerow([word, zipf_frequency(word, "es")])

# Alphabetic CSV
with open("spanish_words_filtered_sorted.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["word", "zipf_frequency"])
    for word in sorted(filtered):
        writer.writerow([word, zipf_frequency(word, "es")])

# Skipped similarity CSV
with open("spanish_words_similarity_skipped.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["filtered", "keep"])
    for filtered_word, keep_word in skipped_similarity:
        writer.writerow([filtered_word, keep_word])

average_length = sum(len(w) for w in filtered) / len(filtered)
min_zipf = min(zipf_frequency(w, "es") for w in filtered)
print(f"[INFO] Selected {len(filtered)} words. Average length: {average_length:.2f}, lowest zipf_frequency: {min_zipf}")
