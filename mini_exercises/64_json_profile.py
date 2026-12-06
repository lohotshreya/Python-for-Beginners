import json
profile = {'name': input('Name: '), 'language': input('Favourite language: ')}
with open('profile.json', 'w', encoding='utf-8') as file: json.dump(profile, file, indent=4)
print('Saved profile.json')
