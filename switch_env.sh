#!/bin/bash

# Script para alternar entre ambientes de desenvolvimento e produção

echo "🔄 Alternador de Ambiente - EduPro Backend"
echo "=========================================="
echo ""
echo "Escolha o ambiente:"
echo "1) 🧪 Desenvolvimento (db_dev.sqlite3)"
echo "2) 🚀 Produção (PostgreSQL)"
echo ""
read -p "Digite 1 ou 2: " choice

case $choice in
  1)
    echo "📋 Copiando .env.development para .env..."
    cp .env.development .env
    echo "✅ Ambiente configurado para DESENVOLVIMENTO"
    echo "📊 Banco de dados: db_dev.sqlite3"
    ;;
  2)
    echo "📋 Copiando .env.production para .env..."
    cp .env.production .env
    echo "✅ Ambiente configurado para PRODUÇÃO"
    echo "⚠️  ATENÇÃO: Configure o DATABASE_URL no arquivo .env com suas credenciais!"
    echo "📊 Banco de dados: PostgreSQL (via DATABASE_URL)"
    ;;
  *)
    echo "❌ Opção inválida!"
    exit 1
    ;;
esac

echo ""
echo "🔄 Para aplicar as mudanças, reinicie o servidor Django:"
echo "   python manage.py runserver"
