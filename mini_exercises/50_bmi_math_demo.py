weight = float(input('Weight kg: ')); height = float(input('Height metres: '))
print('BMI calculation:', round(weight/(height*height), 1) if weight > 0 and height > 0 else 'Enter positive values')
print('This calculation alone is not a health assessment.')
