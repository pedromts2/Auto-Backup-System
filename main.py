import shutil
import os
import time

# Diretório de origem
diretorio_origem = "C:/Users/Desktop/Downloads"

# Diretório de destino
diretorio_destino = "D:/PROGRAMAS AUTOMAÇÃO/Backup"

# Data e hora atual
data_hora = time.strftime("%Y-%m-%d_%H-%M-%S")

# Nome do backup
nome_backup = f"backup_{data_hora}"

# Caminho completo
caminho_backup = os.path.join(diretorio_destino, nome_backup)

# Criando backup ZIP
shutil.make_archive(caminho_backup, 'zip', diretorio_origem)

print(f"✅ Backup criado com sucesso em: {caminho_backup}.zip")
