# Todo List App (Vue.js frontend + Flask + MongoDB backend)

## Estrutura
- `backend/` - API em Python + Flask
  - `app.py` - endpoints REST: GET/POST/PUT/DELETE em `/api/todos`
  - `database.py` - conexão com MongoDB (usa variável de ambiente `MONGO_URI`)
  - `requirements.txt` - dependências Python

- `frontend/` - projeto Vue 3 (Vite)
  - `index.html`, `package.json`, `src/`...

## Como rodar

### Backend
1. Tenha o MongoDB rodando (local ou Atlas). Por padrão o app conecta em `mongodb://localhost:27017/`.
2. Crie e ative um ambiente virtual Python:
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate   # Windows
```
3. Instale dependências:
```bash
pip install -r requirements.txt
```
4. Rode o backend:
```bash
python app.py
```
O backend ficará disponível em `http://127.0.0.1:5000/api/todos`.

### Frontend
1. Acesse a pasta `frontend/`.
2. Instale dependências:
```bash
npm install
```
3. Rode o dev server:
```bash
npm run dev
```
Por padrão o frontend tentará acessar o backend em `http://localhost:5000/api/todos`. Ajuste o endereço se necessário.

## Observações
- O build não vem assinado. Se precisar de APKs/executáveis, será necessário assinar localmente.
- Se preferir, posso adaptar o backend para SQLite ou outro DB.
