# import csv
# from wordfreq import top_n_list

# # Get the top 90,000 Spanish words
# words = top_n_list("es", 90000)

# # Write to a CSV file, one word per line
# with open("spanish_top_90000.csv", "w", newline='', encoding='utf-8') as csvfile:
#     writer = csv.writer(csvfile)
#     for word in words:
#         writer.writerow([word])

import csv
from wordfreq import top_n_list, zipf_frequency

def is_similar(word, accepted_words):
    # Returns True if 'word' is within one edit (Levenshtein distance == 1) of any word in accepted_words.
    # One simple implementation for short words:
    for w in accepted_words:
        if levenshtein_distance(word, w) == 1:
            return True
    return False

def levenshtein_distance(a, b):
    # Standard DP implementation for small strings (length <= 8)
    if a == b:
        return 0
    if abs(len(a) - len(b)) > 1:
        return max(len(a), len(b))  # trivially > 1
    # matrix not needed - optimize for 1 edit distance
    if len(a) == len(b):
        diffs = sum(1 for x, y in zip(a, b) if x != y)
        return diffs
    # try all single insertion/deletion possibilities
    if len(a) > len(b):
        a, b = b, a
    # len(b) == len(a) + 1
    for i in range(len(b)):
        if a == b[:i] + b[i+1:]:
            return 1
    return 2  # otherwise it's > 1

# Step 1: Load initial list
words = top_n_list("es", 8743)

# Step 2: Filter and deduplicate
filtered = []
for word in words:
    if 2 < len(word) < 8 and not is_similar(word, filtered):
        filtered.append(word)

# Step 3: Export to CSV with zipf_frequency
with open("spanish_words_filtered.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["word", "zipf_frequency"])
    for word in filtered:
        zipf = zipf_frequency(word, "es")
        writer.writerow([word, zipf])
