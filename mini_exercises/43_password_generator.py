import secrets, string
length = int(input('Length (8+): '))
alphabet = string.ascii_letters + string.digits + '!@#$%'
print('Generated sample:', ''.join(secrets.choice(alphabet) for _ in range(length))) if length >= 8 else print('Choose at least 8')
