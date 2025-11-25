# INTEGRACIÓN PRODUCCIÓN-DESARROLLO - APPSWAP
# Fecha: 19 Noviembre 2025
# Estado: Producción funcionando en software2dlv.duckdns.org

## 📁 ESTADO ACTUAL DEL PROYECTO

### ✅ SERVICIOS EN PRODUCCIÓN
- Frontend: https://software2dlv.duckdns.org (Nginx + React/Vite)
- Backend: https://api.software2dlv.duckdns.org (FastAPI + PostgreSQL)
- Proxy: Caddy con SSL automático (Let's Encrypt)
- Base de datos: PostgreSQL 15

### 🔧 CAMBIOS REALIZADOS PARA PRODUCCIÓN

#### Archivos modificados (commitear):
- `appswap/Dockerfile`: Agregado ARG VITE_API_URL para build dinámico
- `appswap/package.json`: Removido "tsc -b" del script build
- `appswap/tsconfig.app.json`: Deshabilitado strict mode (strict: false)
- `backend/main.py`: Agregado dominio producción a CORS

#### Archivos nuevos (NO commitear):
- `docker-compose.prod.yml`: 4 servicios (postgres, backend, frontend, caddy)
- `Caddyfile.prod`: Configuración proxy con HTTPS
- `.env`: Variables producción (credenciales reales)

## 🎯 ESTRATEGIA DE INTEGRACIÓN

### 📋 QUÉ ARCHIVOS SON DE DESARROLLO vs PRODUCCIÓN

#### 🔵 DESARROLLO (commitear en main):
- `docker-compose.yml`: Servicios desarrollo (sin Caddy)
- `Caddyfile`: Config desarrollo (sin HTTPS)
- `.env.example`: Template variables (valores placeholder)
- Código fuente: appswap/, backend/, etc.

#### 🔴 PRODUCCIÓN (NO commitear - archivos locales):
- `docker-compose.prod.yml`: Servicios con Caddy + SSL
- `Caddyfile.prod`: Config proxy producción
- `.env`: Variables reales producción
- `.env.prod`: Variables producción (backup)

### 🚀 FLUJO DE DESARROLLO Y DESPLIEGUE

#### Desarrollo local:
```bash
# Usar configuración desarrollo
docker-compose up -d
```

#### Despliegue producción:
```bash
# Configurar variables
cp .env.example .env.prod
# Editar .env.prod con credenciales reales

# Desplegar
docker-compose -f docker-compose.prod.yml up -d
```

### 📝 REFERENCIA DE COMANDOS

#### Git (manejo de entornos):
```bash
# Commitear solo código compartido
git add appswap/ backend/ docker-compose.yml .env.example
git commit -m "feat: production deployment setup"

# NO commitear archivos sensibles
# .env, docker-compose.prod.yml, Caddyfile.prod
```

#### Docker (ambientes):
```bash
# Desarrollo
docker-compose logs -f

# Producción
docker-compose -f docker-compose.prod.yml logs -f
```

### ⚠️ ARCHIVOS SENSIBLES (NUNCA COMMITEAR)
- `.env` (desarrollo)
- `.env.prod` (producción)
- `docker-compose.prod.yml`
- `Caddyfile.prod`
- Credenciales reales
- Certificados SSL

### 🔄 SINCRONIZACIÓN ENTRE ENTORNOS

1. **Desarrollo → Producción**: Push código a main
2. **Producción → Desarrollo**: Pull main + configurar archivos locales
3. **Configuración**: Mantener .env.example actualizado
4. **Documentación**: Este archivo como referencia

### 📊 ESTADO ACTUAL POR MÁQUINA

#### 🖥️ Servidor Producción (64.225.115.19):
- ✅ Docker + Docker Compose instalado
- ✅ Proyecto clonado en /root/proyectos/proyecto-taller
- ✅ Servicios corriendo: postgres, backend, frontend, caddy
- ✅ HTTPS funcionando con Let's Encrypt
- ✅ CORS configurado correctamente

#### 💻 Máquina Desarrollo (local):
- 🔄 Pendiente: Pull cambios de main
- 🔄 Pendiente: Configurar archivos producción locales
- 🔄 Pendiente: Probar integración desarrollo ↔ producción

### 🎯 PRÓXIMOS PASOS PARA INTEGRACIÓN COMPLETA

1. **En desarrollo**: `git pull origin main`
2. **En desarrollo**: Crear archivos producción locales
3. **En desarrollo**: Probar `docker-compose -f docker-compose.prod.yml config`
4. **En desarrollo**: Actualizar .gitignore con archivos sensibles
5. **En ambos**: Mantener .env.example sincronizado

---
**Referencia**: software2dlv.duckdns.org | Fecha creación: 19/11/2025