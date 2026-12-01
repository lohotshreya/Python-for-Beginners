from pathlib import Path
path = Path(input('Text filename: '))
print('Lines:', len(path.read_text(encoding='utf-8').splitlines()) if path.is_file() else 'File not found')
