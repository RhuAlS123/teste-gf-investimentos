# Teste GF — Controle de Investimentos

Aplicação full-stack para cadastrar, editar e excluir investimentos (nome, tipo, valor e data). Feita como teste técnico para estágio, em 2025.

> Este repositório junta os antigos `Teste_GF_FRONT` e `Teste_GF_back`, com o histórico de commits dos dois preservado.

## Funcionalidades

- CRUD de investimentos
- Validações no backend: valor mínimo de R$ 1 e data que não pode ser futura
- Dados salvos em um arquivo JSON (sem banco de dados)

## Tecnologias

| Parte | Stack |
|---|---|
| `frontend/` | React · Vite · Axios |
| `backend/` | Python · Flask · Flask-CORS |

## Como rodar

Abra dois terminais.

**Backend** (porta 5000):

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows  (Linux/Mac: source venv/bin/activate)
pip install -r requirements.txt
python app.py
```

**Frontend** (porta 5173):

```bash
cd frontend
npm install
npm run dev
```

Acesse `http://localhost:5173`. O frontend espera a API em `http://localhost:5000/investments`.

## API

| Método | Rota | Ação |
|---|---|---|
| `GET` | `/investments` | lista todos |
| `POST` | `/investments` | cria um |
| `PUT` | `/investments/<index>` | edita pelo índice |
| `DELETE` | `/investments/<index>` | remove pelo índice |
