names = [x.strip() for x in input('Names separated by commas: ').split(',') if x.strip()]
print('\n'.join(sorted(names, key=str.lower)))
