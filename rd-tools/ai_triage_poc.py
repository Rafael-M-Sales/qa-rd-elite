"""
AI Triage Agent POC - SDET R&D Hub
Demonstração de como Pesquisa e Desenvolvimento (D) pode acelerar a triagem de bugs.
Simula a análise de um log de erro e a sugestão de causa raiz.
"""

def analyze_error_log(log_text):
    print(f"[INFO] Analisando log: {log_text[:50]}...")
    
    # Simulação de lógica de R&D (Poderia ser integrado com OpenAI/Anthropic/Gemini)
    knowledge_base = {
        "TimeoutException": "Lentidão na rede ou serviço backend indisponível. Sugestão: Verificar monitoramento do cluster.",
        "NoSuchElementException": "Possível alteração no DOM ou carregamento lento. Sugestão: Validar se o seletor mudou.",
        "ConnectionRefused": "Ambiente de teste fora do ar. Sugestão: Reiniciar containers via env_cleaner.py."
    }
    
    for error, suggestion in knowledge_base.items():
        if error in log_text:
            return f"[AI Suggestion]: Detectado '{error}'. {suggestion}"
            
    return "[AI Suggestion]: Erro desconhecido. Recomenda-se análise manual via Manual QA."

if __name__ == "__main__":
    sample_log = "Error during execution: org.openqa.selenium.TimeoutException: Expected condition failed waiting for presence of element..."
    result = analyze_error_log(sample_log)
    print("="*50)
    print(result)
    print("="*50)
