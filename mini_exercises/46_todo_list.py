tasks = []
for _ in range(3): tasks.append(input('Add a task: '))
print('Your tasks:')
for number, task in enumerate(tasks, 1): print(number, task)
