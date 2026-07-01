email = input('Email: ').strip()
valid = '@' in email and '.' in email.split('@')[-1] and ' ' not in email
print('Looks valid' if valid else 'Check the format')
