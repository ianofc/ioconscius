import os

print("=== INICIANDO IO CONSCIOS (MODO GUERRILHA) ===")

print("\n[1/3] Rodando Testes de Segurança...")
os.system("pytest tests/")

if not os.path.exists("conscios_brain.db"):
    print("\n[2/3] Criando Banco de Dados Local (SQLite)...")
    print("   -> Será gerado automaticamente ao iniciar o app.")

print("\n[3/3] 🚀 INICIANDO SERVIDOR...")
os.system("uvicorn main:app --reload --host 0.0.0.0 --port 8001")
