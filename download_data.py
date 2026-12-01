
import kagglehub
from pathlib import Path

# 1. Autenticação
kagglehub.login()

print("\nAutenticação concluída!")

# 2. Download da competição Titanic
path = kagglehub.competition_download(
    "titanic",
    output_dir="./data"
)

print("\nDownload concluído!")
print("Local dos arquivos:", path)

# 3. Listar arquivos baixados
print("\nArquivos disponíveis:")

for file in Path(path).iterdir():
    print(file.name)
