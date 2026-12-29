import os
import re

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.txt")) as f:
    text = f.read().lower()

    words = re.findall(r'\w+', text)

    # print(words)
    
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1

        else:
            word_count[word] = 1

    for k, v in sorted(word_count.items(), key=lambda item: item[1], reverse=True)[:5]:
        print(f"{k} {v}")