# 🚀 Backend do Projeto Teste_GF_back

Bem-vindo(a)! Este é o repositório do **backend** do projeto *Teste_estágio*, feito com muito cuidado para integrar com o frontend e simular um sistema de gerenciamento de dados (como investimentos, por exemplo). Ele utiliza Python e arquivos JSON como base de dados.

---

## 🛠️ Tecnologias usadas

- **Python 3.x**
- **Flask** (ou outro framework leve de backend)
- Arquivos **.json** para simular o banco de dados
- **Git** + **GitHub** para versionamento

---

## 📁 Estrutura básica

backend/
│
├── app.py # Arquivo principal do backend
├── db.json # Simulação de base de dados
├── investments.json # Dados de exemplo (investimentos, valores etc)
├── requirements.txt # Dependências do projeto
└── ...

yaml
Copiar
Editar

---

## ▶️ Como rodar o projeto localmente

Se quiser testar aí no seu computador, é só seguir os passos:

1. Clone o repositório:
```bash
git clone https://github.com/RhuAlS123/Teste_GF_back.git
cd Teste_GF_back
(Opcional, mas recomendado) Crie um ambiente virtual:

bash
Copiar
Editar
python -m venv venv
venv\Scripts\activate   # Se estiver no Windows
Instale as dependências:

bash
Copiar
Editar
pip install -r requirements.txt
Agora é só rodar o servidor:

bash
Copiar
Editar
python app.py
Depois disso, o backend deve estar rodando em:
👉 http://localhost:5000

✨ O que esse backend faz?
Expõe rotas com dados do arquivo db.json

Trabalha com dados de investimentos simulados (investments.json)

Está pronto para receber dados do frontend (por exemplo, formulários)

💡 Observações
Este projeto ainda está em fase de testes e aprendizado, então pode evoluir com o tempo. Qualquer sugestão ou melhoria é super bem-vinda!

👤 Feito por
Rhuan Lucas
🔗 github.com/RhuAlS123

css
Copiar
Editar
