note = input('Short note: ')
with open('my_notes.txt', 'a', encoding='utf-8') as file: file.write(note + '\n')
print('Saved to my_notes.txt')
