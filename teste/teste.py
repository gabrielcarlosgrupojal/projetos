import os
from pathlib import Path

# --- 1. Definir o Caminho para a Nova Pasta ---
# O 'Path.cwd()' obtém o diretório de trabalho atual (onde o script está).
# Mude "TESTE_VSCODE" se quiser outro nome para a pasta.
pasta_teste = Path.cwd() / "TESTE_VSCODE"
nome_arquivo = "resultado_teste.txt"
caminho_completo_arquivo = pasta_teste / nome_arquivo

print("--- Verificação da Configuração Python no VS Code ---")
print(f"Diretório de trabalho atual: {Path.cwd()}")

# --- 2. Criar a Pasta (se não existir) ---
try:
    pasta_teste.mkdir(exist_ok=True) # O exist_ok=True evita erro se a pasta já existir
    print(f"\n[SUCESSO] Pasta criada (ou já existia): {pasta_teste}")
except OSError as e:
    print(f"\n[ERRO] Não foi possível criar a pasta '{pasta_teste}'.")
    print(f"Detalhes do erro: {e}")
    # Se falhar aqui, a configuração do PATH ou permissões pode estar incorreta.

# --- 3. Criar e Escrever em um Arquivo ---
try:
    conteudo = f"Teste de Configuração VS Code/Python. Executado em: {os.getcwd()}"
    
    with open(caminho_completo_arquivo, "w") as f:
        f.write(conteudo)
        
    print(f"\n[SUCESSO] Arquivo criado e escrito: {caminho_completo_arquivo}")
    
    # --- 4. Leitura e Confirmação ---
    with open(caminho_completo_arquivo, "r") as f:
        conteudo_lido = f.read()
        
    print(f"[SUCESSO] Conteúdo lido do arquivo: '{conteudo_lido}'")
    
except IOError as e:
    print(f"\n[ERRO] Não foi possível criar/escrever no arquivo '{caminho_completo_arquivo}'.")
    print(f"Detalhes do erro: {e}")
    # Se falhar aqui, o Python pode não ter as permissões necessárias.

print("\n--- Fim do Teste ---")