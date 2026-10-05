a = set(input('First comma-separated list: ').split(','))
b = set(input('Second comma-separated list: ').split(','))
print('Common:', sorted(x.strip() for x in a & b))
