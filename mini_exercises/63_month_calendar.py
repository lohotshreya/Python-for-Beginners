import calendar
year = int(input('Year: ')); month = int(input('Month 1-12: '))
print(calendar.month(year, month) if 1 <= month <= 12 else 'Invalid month')
