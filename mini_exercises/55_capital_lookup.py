capitals = {'India':'New Delhi', 'France':'Paris', 'Japan':'Tokyo', 'Italy':'Rome'}
country = input('Country: ').title()
print(capitals.get(country, 'Not in sample dictionary'))
