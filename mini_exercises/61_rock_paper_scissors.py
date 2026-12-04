import random
options = ['rock', 'paper', 'scissors']
user = input('rock/paper/scissors: ').lower(); computer = random.choice(options)
print('Computer:', computer)
if user not in options: print('Invalid choice')
elif user == computer: print('Tie')
elif (user, computer) in [('rock','scissors'),('paper','rock'),('scissors','paper')]: print('You win')
else: print('Computer wins')
