n = int(input('Integer: '))
prime = n >= 2 and all(n % d for d in range(2, int(n**0.5) + 1))
print('Prime' if prime else 'Not prime')
