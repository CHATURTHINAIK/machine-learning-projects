import re

with open("ml-foundations\day1_python\data.txt") as f:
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