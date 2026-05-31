from collections import Counter
import re

file = input("Ввеедите название текстового файла ")

with open(file, "r", encoding="utf-8") as f:
    data = f.read()

words = re.findall(r'\b\w+\b', data.lower())
print(f"Количество слов: {len(words)}")

print(f"Количество предложений: {len(re.split(r'[.!?]+', data)) - 1}")

most_common_words = Counter(data.strip(" !?,.-:;").lower().split()).most_common(5)
print("Самые частые слова:")
for word, count in most_common_words:
        print(f"{word} - {count} раз")