# Feature: SOPORTE

## Responsabilidad
Comunicación con usuarios, mensajes de contacto, notificaciones y guías.

## Componentes Principales

### Páginas Públicas
- `Contact.tsx` - Formulario de contacto público
- `ForBuyers.tsx` - Información para compradores
- `ForVendors.tsx` - Información para vendedores
- `LandingHome.tsx` - Página de inicio
- `BuyerGuide.tsx` - Guía para compradores

### Componentes Compartidos
- `components/Notifications.tsx` - Sistema de notificaciones (usuario y desarrollador)

### Para Usuarios y Desarrolladores
- `usuario/Guide.tsx` - Guía del usuario
- `desarrollador/Guide.tsx` - Guía del desarrollador

## Casos de Uso
1. Enviar mensaje desde contacto público
2. Ver y gestionar notificaciones
3. Marcar notificaciones como leídas
4. Consultar guías de ayuda
5. Ver información institucional

## APIs Utilizadas
- POST `/public/contacto` - Enviar mensaje
- GET `/usuario/notificaciones` - Listar notificaciones
- PUT `/usuario/notificaciones/{id}/leer` - Marcar leída
- PUT `/usuario/notificaciones/leer-todas` - Marcar todas
- GET `/usuario/notificaciones/no-leidas/count` - Contar no leídas
- (Mismo set para `/desarrollador/notificaciones`)

## Estructura Actual
Los archivos están en:
- `features/public/` - Páginas públicas
- `features/usuario/Guide.tsx`
- `features/desarrollador/Guide.tsx`
- `components/Notifications.tsx`

## Archivos Migrados
Ya movidos a `features/soporte/`:
- Contact.tsx
- ForBuyers.tsx
- ForVendors.tsx
- LandingHome.tsx
- BuyerGuide.tsx
- routes.tsx (public)

## Componentes de Notificaciones
El componente `Notifications.tsx` es transversal y se usa en ambos layouts (usuario y desarrollador).
Se mantiene en `components/` por conveniencia pero pertenece conceptualmente a este dominio.
