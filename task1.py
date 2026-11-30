text = "Съешь ещё ещё этих этих этих мягких французских булок, да выпей чаю ЭтиХ."

# Очистка и разбиение
words = text.lower().replace(".", "").replace(",", "").split()

# Через словарь (Dict Comprehension)
word_freq = {word: words.count(word) for word in set(words)}

# Или через обычный цикл
# word_freq = {}
# for word in words:
#     word_freq[word] = word_freq.get(word, 0) + 1

# Поиск максимума
most_common = max(word_freq, key=word_freq.get)

print(f"Словарь частот: {word_freq}")
print(f"Самое частое: {most_common} ({word_freq[most_common]} раз)")
