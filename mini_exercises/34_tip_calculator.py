bill = float(input('Bill: ')); percent = float(input('Tip %: '))
tip = bill * percent / 100
print('Tip:', round(tip, 2), '| Total:', round(bill + tip, 2))
