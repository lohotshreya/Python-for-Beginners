expenses = [float(x) for x in input('Expenses separated by spaces: ').split()]
print('Total spent:', round(sum(expenses), 2), '| Largest:', max(expenses) if expenses else 0)
