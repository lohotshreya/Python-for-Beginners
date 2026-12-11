nums = [float(x) for x in input('Numbers separated by spaces: ').split()]
print('Count:', len(nums), 'Min:', min(nums), 'Max:', max(nums), 'Average:', sum(nums)/len(nums)) if nums else print('No numbers')
