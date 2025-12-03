import csv
import re
from wordfreq import iter_wordlist, zipf_frequency

exclude_words = {"the", "través"}

def has_symbol(word):
    return bool(re.search(r"[^a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]", word))

def is_similar(word, accepted_words, word_zipf):
    for w in accepted_words:
        if levenshtein_distance(word, w) == 1:
            # Debug: only for high freq words
            if word_zipf > 4:
                print(f"[DEBUG] Filtered '{word}' due to similarity with '{w}' (zipf>4)")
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
zipf_freqs = [] # record frequencies to avoid recomputation
for word in iter_wordlist("es"):
    if word in exclude_words:
        continue
    if not (2 < len(word) < 8):
        continue
    if len(word) < 4 and has_symbol(word):
        continue
    zfreq = zipf_frequency(word, "es")
    if is_similar(word, filtered, zfreq):
        continue
    filtered.append(word)
    zipf_freqs.append(zfreq)
    if len(filtered) >= 7800:
        break

# CSV in frequency order
with open("spanish_words_filtered.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["word", "zipf_frequency"])
    for word, zfreq in zip(filtered, zipf_freqs):
        writer.writerow([word, zfreq])

# CSV sorted alphabetically
sorted_items = sorted(zip(filtered, zipf_freqs), key=lambda x: x[0])
with open("spanish_words_filtered_sorted.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["word", "zipf_frequency"])
    for word, zfreq in sorted_items:
        writer.writerow([word, zfreq])

# Debug message (average length & min zipf frequency)
average_length = sum(len(w) for w in filtered) / len(filtered)
min_zipf = min(zipf_freqs)
print(f"[INFO] Selected {len(filtered)} words. Average length: {average_length:.2f}, lowest zipf_frequency: {min_zipf}", file=sys.stderr)
