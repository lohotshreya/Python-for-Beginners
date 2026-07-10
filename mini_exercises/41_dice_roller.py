import random
count = int(input('Number of rolls: '))
rolls = [random.randint(1, 6) for _ in range(max(0, count))]
print(rolls, '| Total:', sum(rolls))
