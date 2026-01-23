# 🗄️ Guia Rápido - Dois Bancos de Dados

## ✅ Configuração Concluída!

Agora você tem **dois bancos de dados completamente separados**:

### 🧪 Banco de DESENVOLVIMENTO (Testes)
- **Arquivo**: `db_dev.sqlite3`
- **Uso**: Desenvolvimento local
- **Status**: ✅ Criado e configurado
- **Dados**: NÃO vão para produção

### 🚀 Banco de PRODUÇÃO
- **Arquivo**: Configurável (PostgreSQL recomendado)
- **Uso**: Servidor de produção
- **Status**: ⚙️ Precisa ser configurado quando for fazer deploy
- **Dados**: Dados reais dos usuários

---

## 🎯 Como Usar

### Para Desenvolver (Modo Atual)
Você já está em modo desenvolvimento! Apenas rode:
```bash
python manage.py runserver
```

Todos os dados que você criar vão para `db_dev.sqlite3` e **NÃO** vão aparecer em produção.

### Para Trocar de Ambiente
Use o script automático:
```bash
./switch_env.sh
```

Ou manualmente:
```bash
# Para desenvolvimento
cp .env.development .env

# Para produção
cp .env.production .env
```

---

## 📊 Bancos Atuais

Você tem dois arquivos SQLite agora:
- `db.sqlite3` - Seu banco antigo (pode deletar se quiser)
- `db_dev.sqlite3` - Novo banco de desenvolvimento ✅

---

## ⚠️ IMPORTANTE

1. **Desenvolvimento**: Use `db_dev.sqlite3` (já configurado)
2. **Produção**: Configure PostgreSQL no `.env.production` quando for fazer deploy
3. **Os dois bancos são SEPARADOS**: dados em um NÃO aparecem no outro
4. **Nunca commite** o arquivo `.env` com dados sensíveis

---

## 🔧 Próximos Passos

### Para continuar desenvolvendo:
```bash
# Criar um usuário admin no banco de desenvolvimento
source .venv/bin/activate
python manage.py createsuperuser

# Rodar o servidor
python manage.py runserver
```

### Para configurar produção (quando for fazer deploy):
1. Edite `.env.production`
2. Configure o `DATABASE_URL` com PostgreSQL
3. Rode `./switch_env.sh` e escolha produção
4. Execute as migrações: `python manage.py migrate`

---

📖 Para mais detalhes, veja: `AMBIENTES.md`
