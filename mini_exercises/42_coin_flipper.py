import random
count = int(input('Number of flips: '))
flips = [random.choice(['Heads', 'Tails']) for _ in range(max(0, count))]
print(flips, '| Heads:', flips.count('Heads'), '| Tails:', flips.count('Tails'))
