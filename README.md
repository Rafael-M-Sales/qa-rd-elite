# 🚀 QA R&D Innovation Hub — Elite Quality Engineering

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Java 21](https://img.shields.io/badge/Java-21-orange?logo=java&logoColor=white)](https://www.oracle.com/java/)
[![Playwright](https://img.shields.io/badge/Playwright-v1.4x-green?logo=playwright&logoColor=white)](https://playwright.dev/)
[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)](https://www.python.org/)
[![n8n](https://img.shields.io/badge/Automation-n8n-red?logo=n8n&logoColor=white)](https://n8n.io/)

Este é um ecossistema de **Engenharia de Qualidade** de alta performance, desenvolvido para transcender a automação convencional. O projeto integra validação de front-end, ferramentas de suporte baseadas em IA (R&D) e visibilidade executiva em um único hub tecnológico.

---

## 🏗️ Arquitetura do Projeto

O sistema foi desenhado seguindo princípios de arquitetura modular para garantir escalabilidade e independência entre as camadas de validação e desenvolvimento.

```mermaid
graph TD
    repo["📦 GitHub Repository (qa-rd-elite)"] --> environment["💻 Local / CI Environment"]
    
    subgraph "Core & Tools"
        environment --> core["🎭 Automation Core (Java + Playwright)"]
        environment --> rd["⚙️ R&D Tools (Python + AI)"]
        environment --> reporting["📊 Reporting Dashboard (Web)"]
    end
    
    subgraph "Outputs"
        core --> allure["📈 Allure Report"]
        rd --> data["💾 Generated Test Data"]
        reporting --> metrics["📉 Executive KPIs"]
    end
```

---

## 📂 Estrutura do Ecossistema

### 1. **Automation Core (QA Core)**
O motor principal de testes, focado em performance e manutenibilidade.
- **Tecnologias:** Java 21, Playwright, Cucumber, Maven.
- **Destaque:** `BrowserFactory` com suporte nativo a execuções paralelas seguras via `ThreadLocal`.
- **Local:** `/automation-java-cucumber`

### 2. **R&D Innovation Tools (D - Development)**
Ferramentas de engenharia para acelerar o ciclo de vida de testes.
- **Data Factory:** Geração sintética de massa de dados complexas.
- **AI Triage POC:** Diagnóstico automatizado de bugs via inteligência artificial.
- **n8n Bridge:** Integração com orquestradores de IA externos.
- **Local:** `/rd-tools`

### 3. **Executive Dashboard (R - Reporting)**
Visibilidade de ponta a ponta com design de alta fidelidade.
- **Estética:** Glassmorphism & Dark Mode.
- **Local:** `/reporting-dashboard`

---

## 🚀 Como Executar

### Pré-requisitos
- **Java 21+** e **Maven** instalado.
- **Python 3.12+** instalado.
- **Docker** (para infraestrutura completa).

### Guia Rápido
1.  **Limpar Ambiente & Gerar Dados:**
    ```bash
    python rd-tools/env_cleaner.py
    python rd-tools/data_factory.py
    ```
2.  **Executar Testes de Regressão:**
    ```bash
    cd automation-java-cucumber
    mvn test
    ```
3.  **Visualizar Resultados:**
    - Abra `reporting-dashboard/index.html` para visibilidade executiva.
    - Gere o Allure Report conforme configurado no projeto.

---

## 🛠️ DevOps e CI/CD
O projeto inclui suporte nativo para **Docker Compose** (`devops-infra/`) e pipelines configurados via **GitHub Actions**, garantindo que cada commit passe por um rigoroso *Quality Gate*.

---
