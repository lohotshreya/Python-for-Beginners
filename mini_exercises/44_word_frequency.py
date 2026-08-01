from collections import Counter
words = input('Sentence: ').lower().split()
for word, count in Counter(words).most_common(): print(word, count)
