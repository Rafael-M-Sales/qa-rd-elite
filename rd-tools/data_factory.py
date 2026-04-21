"""
Data Factory Module - SDET R&D Hub
Este script automatiza a geração de massa de dados para testes, 
representando a vertente "Development" (D) do papel de QA/R+D.
"""
import json
import random
import os
from datetime import datetime

def generate_user_data(count=10):
    users = []
    first_names = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo", "Fernanda"]
    last_names = ["Silva", "Santos", "Oliveira", "Souza", "Pereira", "Costa"]
    
    for i in range(count):
        fname = random.choice(first_names)
        lname = random.choice(last_names)
        user = {
            "id": i + 1,
            "name": f"{fname} {lname}",
            "email": f"{fname.lower()}.{lname.lower()}{random.randint(100, 999)}@example.com",
            "role": random.choice(["ADMIN", "USER", "EDITOR"]),
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        users.append(user)
    return users

def save_to_json(data, filename="test_data.json"):
    output_path = os.path.join(os.path.dirname(__file__), filename)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"[SUCCESS] Massa de dados gerada com sucesso em: {output_path}")

if __name__ == "__main__":
    print("[INIT] Iniciando R&D Data Factory...")
    massa = generate_user_data(5)
    save_to_json(massa)
