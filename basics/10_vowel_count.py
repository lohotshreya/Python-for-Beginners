text = input('Text: ').lower()
print('Vowels:', sum(ch in 'aeiou' for ch in text))
