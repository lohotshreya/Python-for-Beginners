total = float(input('Total bill: ')); people = int(input('People: '))
print('Each pays:', round(total/people, 2) if people > 0 else 'People must be positive')
