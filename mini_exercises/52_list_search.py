items = [x.strip() for x in input('Comma-separated items: ').split(',')]
target = input('Find: ').strip()
print('Position:', items.index(target)+1 if target in items else 'Not found')
