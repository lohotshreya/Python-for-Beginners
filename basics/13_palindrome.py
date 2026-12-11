text = ''.join(ch.lower() for ch in input('Text: ') if ch.isalnum())
print('Palindrome' if text == text[::-1] else 'Not a palindrome')
