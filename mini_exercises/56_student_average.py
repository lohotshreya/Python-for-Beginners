marks = [float(input(f'Mark {i}: ')) for i in range(1, 4)]
print('Average:', sum(marks)/len(marks), '| Highest:', max(marks), '| Lowest:', min(marks))
