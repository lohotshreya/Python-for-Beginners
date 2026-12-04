import time
seconds = int(input('Seconds: '))
for remaining in range(max(0, seconds), 0, -1):
    print(remaining); time.sleep(1)
print('Time is up!')
