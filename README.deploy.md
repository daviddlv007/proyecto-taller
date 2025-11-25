# Comandos para desarrollo vs producción

## Desarrollo
docker-compose up -d

## Producción
cp .env.example .env  # Configurar variables
docker-compose -f docker-compose.prod.yml up -d
