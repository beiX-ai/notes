import string
text = input("输入 text: ")
text = text.lower()
for p in string.punctuation: 
    text = text.replace(p, " ")
words = text.split()
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
for word, n in sorted(counts.items(), key=lambda kv: kv[1], reverse=True):
    print(f"{word}: {n}")