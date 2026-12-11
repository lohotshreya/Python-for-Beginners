n = int(input('Non-negative integer: '))
result = 1
for i in range(2, n + 1): result *= i
print('Factorial:', result if n >= 0 else 'Invalid input')
