import shutil
import os
import time

# Diretório de origem (o diretório que você deseja fazer backup)
diretorio_origem = "C:/Users/Desktop/Downloads"

# Diretório de destino (onde você deseja salvar o backup)
diretorio_destino = "D:/PROGRAMAS AUTOMAÇÃO/Backup"

# Nome do arquivo de backup (incluindo data e hora)
data_hora = time.strftime("Programacao")
nome_arquivo_backup = f"backup_{data_hora}.zip"

# Caminho completo para o arquivo de backup
caminho_arquivo_backup = os.path.join(diretorio_destino, nome_arquivo_backup)

# Crie um arquivo ZIP para o backup
shutil.make_archive(caminho_arquivo_backup, 'zip', diretorio_origem)

print(f"Backup criado com sucesso em {caminho_arquivo_backup}")
