name = input('Full name: ').split()
print('Initials:', ''.join(part[0].upper() for part in name if part))
