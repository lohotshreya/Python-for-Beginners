questions = [('Function keyword?', 'def'), ('Boolean type?', 'bool'), ('Comment symbol?', '#')]
score = 0
for question, answer in questions:
    score += input(question + ' ').strip().lower() == answer
print('Score:', score, '/', len(questions))
