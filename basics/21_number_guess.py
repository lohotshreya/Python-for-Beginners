import random
secret = random.randint(1, 20)
guess = 0
while guess != secret:
    guess = int(input('Guess 1-20: '))
    print('Higher' if guess < secret else 'Lower' if guess > secret else 'Correct!')
