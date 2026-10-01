text = input('Text to mask: '); keep = int(input('Visible characters: '))
keep = max(0, min(keep, len(text)))
print(text[:keep] + '*'*(len(text)-keep))
