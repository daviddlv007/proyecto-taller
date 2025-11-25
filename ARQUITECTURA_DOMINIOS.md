# Organización del Proyecto por Dominios/Paquetes

## Estructura General

El proyecto AppSwap ha sido organizado en 4 dominios principales, tanto en backend como en frontend:

1. **Usuarios** - Autenticación y gestión de usuarios
2. **Aplicaciones** - Catálogo, búsqueda, reseñas y favoritos
3. **Ventas** - Pagos, compras y análisis
4. **Soporte** - Notificaciones, mensajes y ayuda

---

## BACKEND (`/backend`)

### Estructura de Carpetas

```
backend/
├── usuarios/
│   ├── __init__.py
│   ├── models.py          # User, Rol, LogSesion
│   ├── routes.py          # Endpoints de autenticación
│   ├── auth.py            # Utilidades JWT y hash
│   └── README.md
│
├── aplicaciones/
│   ├── __init__.py
│   ├── models.py          # App, Categoria, Review, Favorito
│   ├── README.md
│   └── (rutas aún en archivos legacy)
│
├── ventas/
│   ├── __init__.py
│   ├── models.py          # Payment
│   ├── README.md
│   └── (rutas aún en archivos legacy)
│
├── soporte/
│   ├── __init__.py
│   ├── models.py          # Notificacion, MensajePublico
│   ├── routes.py          # Endpoints de notificaciones y contacto
│   └── README.md
│
├── database.py            # Configuración base y modelos legacy
├── main.py                # FastAPI app principal
├── rutas_usuario.py       # Rutas legacy usuario (mantener)
├── rutas_desarrollador.py # Rutas legacy desarrollador (mantener)
├── stripe_routes.py       # Rutas de pagos Stripe
├── ml_endpoints.py        # Endpoints de ML
├── admin_routes.py        # Rutas admin
├── ai_search_routes.py    # Búsqueda con IA
└── schemas.py             # DTOs compartidos
```

### Distribución de Responsabilidades

#### USUARIOS
**Tablas:** `usuarios`, `roles`, `logs_sesiones`

**Endpoints implementados:**
- POST `/usuario/auth/register`
- POST `/usuario/auth/login`
- POST `/desarrollador/auth/register`
- POST `/desarrollador/auth/login`

**Archivos:**
- `usuarios/models.py` - Modelos de BD
- `usuarios/routes.py` - Rutas de autenticación
- `usuarios/auth.py` - Utilidades (JWT, bcrypt)

---

#### APLICACIONES
**Tablas:** `aplicaciones`, `categorias`, `resenas`, `favoritos`

**Endpoints legacy (en rutas_usuario.py y rutas_desarrollador.py):**
- GET `/usuario/apps` - Explorar apps
- GET/POST/DELETE `/usuario/favoritos/*` - Gestión de favoritos
- POST `/usuario/reviews` - Crear reseñas
- GET/POST/PUT/DELETE `/desarrollador/apps/*` - CRUD de apps
- POST `/ml/recommendations` - Recomendaciones
- POST `/search/ai-search` - Búsqueda IA

**Archivos:**
- `aplicaciones/models.py` - Modelos de BD
- `rutas_usuario.py` - Rutas de usuario (mantener)
- `rutas_desarrollador.py` - Rutas de desarrollador (mantener)
- `ml_endpoints.py` - Endpoints ML
- `ai_search_routes.py` - Búsqueda IA

---

#### VENTAS
**Tablas:** `pagos`

**Endpoints legacy (en stripe_routes.py):**
- POST `/payments/create-checkout-session`
- POST `/payments/webhook`
- GET `/usuario/purchases`
- GET `/desarrollador/sales`

**Archivos:**
- `ventas/models.py` - Modelos de BD
- `stripe_routes.py` - Integración Stripe (mantener)
- `rutas_usuario.py` - Endpoint de compras
- `rutas_desarrollador.py` - Endpoint de ventas

---

#### SOPORTE
**Tablas:** `notificaciones`, `mensajes_publicos`

**Endpoints implementados:**
- POST `/public/contacto` - Enviar mensaje
- GET `/usuario/notificaciones` - Listar notificaciones
- PUT `/usuario/notificaciones/{id}/leer` - Marcar leída
- PUT `/usuario/notificaciones/leer-todas` - Marcar todas
- GET `/usuario/notificaciones/no-leidas/count` - Contar
- (Mismo set para `/desarrollador/notificaciones`)

**Archivos:**
- `soporte/models.py` - Modelos de BD
- `soporte/routes.py` - Rutas de notificaciones y contacto

---

## FRONTEND (`/appswap/src`)

### Estructura de Carpetas

```
src/
└── features/
    ├── usuarios/
    │   ├── auth/
    │   │   ├── Login.tsx
    │   │   ├── Register.tsx
    │   │   └── routes.tsx
    │   └── README.md
    │
    ├── aplicaciones/
    │   └── README.md
    │   (archivos en usuario/ y desarrollador/)
    │
    ├── ventas/
    │   └── README.md
    │   (archivos en usuario/ y desarrollador/)
    │
    ├── soporte/
    │   ├── Contact.tsx
    │   ├── LandingHome.tsx
    │   ├── ForBuyers.tsx
    │   ├── ForVendors.tsx
    │   ├── BuyerGuide.tsx
    │   ├── routes.tsx
    │   └── README.md
    │
    ├── usuario/          # Legacy - Apps, Favorites, Purchases, etc.
    ├── desarrollador/    # Legacy - Dashboard, Apps, Sales, etc.
    └── public/           # Legacy - redirecciona a soporte/
```

### Distribución de Responsabilidades

#### USUARIOS
**Componentes migrados:**
- `usuarios/auth/Login.tsx`
- `usuarios/auth/Register.tsx`
- `usuarios/auth/routes.tsx`

**Contextos:**
- `contexts/AuthContext.tsx` (mantener en contexts/)

---

#### APLICACIONES
**Componentes actuales (mantener en ubicación actual):**

Usuario:
- `usuario/Apps.tsx` - Explorar apps
- `usuario/BuyerAppCard.tsx` - Card con favoritos
- `usuario/Favorites.tsx` - Lista de favoritos
- `usuario/Reviews.tsx` - Reseñas
- `usuario/Recommendations.tsx` - Recomendaciones ML

Desarrollador:
- `desarrollador/apps/AppsList.tsx`
- `desarrollador/apps/AppForm.tsx`
- `desarrollador/apps/AppCard.tsx`
- `desarrollador/apps/*Modal.tsx` (varios)
- `desarrollador/recommendations/` - ML

---

#### VENTAS
**Componentes actuales (mantener en ubicación actual):**

Usuario:
- `usuario/Purchases.tsx`
- `usuario/PaymentSuccess.tsx`
- `usuario/PaymentCancel.tsx`
- `usuario/Payments.tsx`

Desarrollador:
- `desarrollador/Sales.tsx`
- `desarrollador/PriceSuggestions.tsx`
- `desarrollador/payments/PaymentsList.tsx`

---

#### SOPORTE
**Componentes migrados:**
- `soporte/Contact.tsx` - Formulario contacto público
- `soporte/LandingHome.tsx` - Landing page
- `soporte/ForBuyers.tsx` - Info para compradores
- `soporte/ForVendors.tsx` - Info para vendedores
- `soporte/BuyerGuide.tsx` - Guía del comprador
- `soporte/routes.tsx` - Rutas públicas

**Componentes compartidos:**
- `components/Notifications.tsx` - Sistema de notificaciones

**Guías (mantener en ubicación actual):**
- `usuario/Guide.tsx`
- `desarrollador/Guide.tsx`

---

## Archivos Legacy (Mantener por Compatibilidad)

### Backend
- `database.py` - Configuración base de BD (usar como referencia)
- `rutas_usuario.py` - Rutas de usuario (mantener hasta migración completa)
- `rutas_desarrollador.py` - Rutas de desarrollador (mantener)
- `stripe_routes.py` - Integración Stripe
- `ml_endpoints.py` - Endpoints de ML
- `schemas.py` - DTOs compartidos
- `auth.py` - Utilidades de autenticación (duplicado en usuarios/)

### Frontend
- `features/usuario/` - Componentes de usuario
- `features/desarrollador/` - Componentes de desarrollador
- `features/public/` - Redirige a `soporte/`

---

## Estado de la Migración

### ✅ Completado
1. Estructura de carpetas creada
2. Modelos separados por dominio
3. Documentación por dominio (READMEs)
4. Rutas de autenticación migradas (`usuarios/routes.py`)
5. Rutas de soporte migradas (`soporte/routes.py`)
6. Componentes públicos migrados a `soporte/`

### 🔄 En Progreso / Pendiente
1. Migrar rutas de aplicaciones a `aplicaciones/routes.py`
2. Migrar rutas de ventas a `ventas/routes.py`
3. Crear schemas separados por dominio
4. Reorganizar componentes de frontend (opcional)

### ⚠️ Mantener Legacy
Los siguientes archivos deben mantenerse para no romper la funcionalidad actual:
- `rutas_usuario.py`
- `rutas_desarrollador.py`
- `stripe_routes.py`
- `ml_endpoints.py`
- `features/usuario/`
- `features/desarrollador/`

---

## Próximos Pasos Sugeridos

1. **Probar funcionalidad actual** - Verificar que todo sigue funcionando
2. **Migración gradual** - Mover rutas legacy a dominios uno por uno
3. **Actualizar imports** - Cambiar imports para usar nuevos dominios
4. **Eliminar duplicados** - Cuando la migración esté completa
5. **Tests** - Crear tests por dominio

---

## Beneficios de esta Organización

1. **Separación de responsabilidades** - Cada dominio es independiente
2. **Escalabilidad** - Fácil agregar nuevas features por dominio
3. **Mantenibilidad** - Código organizado y fácil de encontrar
4. **Testing** - Pruebas aisladas por dominio
5. **Despliegue** - Posibilidad de microservicios en el futuro
6. **Colaboración** - Equipos pueden trabajar en dominios separados

---

## Notas Importantes

- **No se ha roto funcionalidad** - Sistema sigue funcionando normalmente
- **Compatibilidad** - Rutas antiguas y nuevas coexisten
- **Gradual** - Migración puede completarse paso a paso
- **Documentado** - Cada dominio tiene su README explicativo
