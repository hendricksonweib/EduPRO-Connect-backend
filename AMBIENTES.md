# EduPro Backend - Configuração de Ambientes

Este projeto suporta **dois ambientes separados** com bancos de dados independentes:

## 🧪 Ambiente de Desenvolvimento (Testes)
- **Banco de dados**: `db_dev.sqlite3` (SQLite local)
- **Uso**: Para desenvolvimento e testes locais
- **Dados**: NÃO vão para produção

## 🚀 Ambiente de Produção
- **Banco de dados**: PostgreSQL (configurável)
- **Uso**: Para o servidor de produção
- **Dados**: Dados reais dos usuários

---

## 📝 Como Usar

### Opção 1: Usar o Script Automático (Recomendado)

```bash
# Tornar o script executável (apenas na primeira vez)
chmod +x switch_env.sh

# Executar o script
./switch_env.sh
```

O script vai perguntar qual ambiente você quer usar e configurar automaticamente.

### Opção 2: Configuração Manual

#### Para Desenvolvimento:
```bash
cp .env.development .env
python manage.py runserver
```

#### Para Produção:
```bash
cp .env.production .env
# Edite o arquivo .env e configure o DATABASE_URL
python manage.py runserver
```

---

## 🗄️ Bancos de Dados

### Desenvolvimento (db_dev.sqlite3)
- Arquivo SQLite local
- Criado automaticamente ao rodar migrações
- Use para testes sem afetar produção

### Produção (PostgreSQL)
- Requer configuração do `DATABASE_URL` no `.env.production`
- Formato: `postgresql://usuario:senha@host:porta/nome_do_banco`
- Exemplo: `postgresql://edupro:senha123@localhost:5432/edupro_production`

---

## 🔧 Comandos Úteis

### Criar/Atualizar banco de desenvolvimento:
```bash
# Certifique-se de estar em modo desenvolvimento
cp .env.development .env

# Execute as migrações
python manage.py migrate

# Crie um superusuário (se necessário)
python manage.py createsuperuser
```

### Criar/Atualizar banco de produção:
```bash
# Mude para modo produção
cp .env.production .env

# Configure o DATABASE_URL no .env
# Depois execute as migrações
python manage.py migrate

# Crie um superusuário (se necessário)
python manage.py createsuperuser
```

---

## ⚠️ Importante

1. **NUNCA** commite o arquivo `.env` com dados sensíveis
2. O arquivo `.env.production` deve ter credenciais reais apenas no servidor
3. Os dois bancos são **completamente separados**
4. Dados criados em desenvolvimento **NÃO** aparecem em produção

---

## 📁 Arquivos de Configuração

- `.env` - Arquivo ativo (não commitar)
- `.env.development` - Template para desenvolvimento
- `.env.production` - Template para produção (editar com dados reais)
- `.env.example` - Exemplo de configuração
- `switch_env.sh` - Script para alternar ambientes

---

## 🔐 Gerar Secret Key para Produção

```bash
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

Copie a chave gerada e cole no `SECRET_KEY` do `.env.production`.
