sample = input('Enter a sample password: ')
print('Length:', len(sample), '| At least 8 characters' if len(sample) >= 8 else '| Try a longer one')
print('Never share real passwords in practice programs.')
