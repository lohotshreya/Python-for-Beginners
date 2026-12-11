digits = input('Whole number: ').lstrip('-')
print('Digit sum:', sum(int(ch) for ch in digits) if digits.isdigit() and digits else 'Invalid number')
