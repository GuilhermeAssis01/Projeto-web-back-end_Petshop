# 🐾 Pet Shop Manager - Backend

## Estrutura
```
petshop-manager/
├── backend/
│   ├── app.py          # Servidor Flask
│   ├── database.py     # Conexão MySQL
│   ├── models.py       # Lógica de negócio
│   └── routes.py       # Endpoints da API
├── banco.sql           # Script SQL
├── requirements.txt    # Dependências Python
└── README.md
```

## Pré-requisitos
- Python 3.8+
- MySQL 8.0+

## Instalação

1. **Crie o banco de dados:**
```bash
mysql -u root -p < banco.sql
```

2. **Configure a senha do MySQL** em `backend/database.py` (linha 7)

3. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

4. **Rode o servidor:**
```bash
cd backend
python app.py
```

## Endpoints da API

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/produtos` | Lista produtos (ordem alfabética) |
| POST | `/api/produtos` | Cadastra produto |
| GET | `/api/produtos/<id>` | Busca produto por ID |
| POST | `/api/vendas` | Registra venda |
| GET | `/api/vendas` | Lista vendas |

### Exemplos

**Cadastrar produto:**
```bash
curl -X POST http://localhost:5000/api/produtos \
  -H "Content-Type: application/json" \
  -d '{"nome": "Ração Premium 15kg", "preco": 89.90, "quantidade_estoque": 50}'
```

**Realizar venda:**
```bash
curl -X POST http://localhost:5000/api/vendas \
  -H "Content-Type: application/json" \
  -d '{"produto_id": 1, "quantidade": 2}'
```
