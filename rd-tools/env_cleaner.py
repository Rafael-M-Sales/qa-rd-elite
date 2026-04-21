"""
Environment Cleaner Utility - SDET R&D Hub
Script para automação de tarefas de infraestrutura e limpeza de ambiente.
Representa a vertente 'Development' (D) focada em produtividade do time.
"""
import os
import shutil
import tempfile

def clean_test_artifacts():
    print("[INFO] Iniciando limpeza de artefatos de teste...")
    
    # Limpeza de pastas de evidências (descarta sucessos antigos)
    target_dirs = ["test-results", "allure-results", "screenshots"]
    
    for folder in target_dirs:
        if os.path.exists(folder):
            try:
                shutil.rmtree(folder)
                print(f"[SUCCESS] Pasta '{folder}' removida.")
            except Exception as e:
                print(f"[ERROR] Falha ao remover '{folder}': {e}")
        else:
            print(f"[SKIP] Pasta '{folder}' não encontrada.")

def reset_local_db_cache():
    # Simulação de comando para resetar containers ou caches locais
    print("[INFO] Resetando cache local do ambiente efêmero...")
    # Em um cenário real, poderíamos rodar subprocess.run(["docker", "compose", "restart"])
    print("[SUCCESS] Cache de dados resetado com sucesso.")

if __name__ == "__main__":
    print("--- Hub R&D: Environment Cleaner ---")
    clean_test_artifacts()
    reset_local_db_cache()
    print("--- Limpeza Concluída ---")
