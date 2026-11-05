from pathlib import Path
path = Path('my_notes.txt')
print(path.read_text(encoding='utf-8') if path.exists() else 'Run file_writer first')
