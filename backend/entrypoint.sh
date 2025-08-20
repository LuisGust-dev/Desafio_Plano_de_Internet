#!/usr/bin/env bash
set -e

# Espera pelo Postgres
echo "Aguardando banco em ${DB_HOST}:${DB_PORT}..."
until nc -z "$DB_HOST" "$DB_PORT"; do
  sleep 1
done
echo "Banco pronto."

# Se o projeto ainda não existir, só inicia o servidor (você cria com o comando indicado na etapa 3)
if [ ! -f "manage.py" ]; then
  echo "manage.py não encontrado. Inicie o projeto Django antes de subir o serviço definitivamente."
  # Mantém o container vivo para execuções temporárias (ex.: criar o projeto)
  tail -f /dev/null
else
  python manage.py migrate --noinput
  python manage.py runserver 0.0.0.0:3000
fi
