prices = [float(x) for x in input('Prices separated by spaces: ').split()]
print('Items:', len(prices), '| Total:', round(sum(prices), 2))
