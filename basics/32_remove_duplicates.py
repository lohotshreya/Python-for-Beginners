items = input('Comma-separated items: ').split(',')
print(list(dict.fromkeys(item.strip() for item in items)))
