import shutil
from pathlib import Path


src_file = Path("src/input.html")
backup_dir = Path("backup")
backup_file = backup_dir / src_file.name


backup_dir.mkdir(parents=True, exist_ok=True)


shutil.copy2(src_file, backup_file)

print(f"Arquivo '{src_file}' copiado para '{backup_file}' com sucesso!")
