# Dominio: SOPORTE

## Responsabilidad
Encargado de la comunicación con los usuarios, soporte y notificaciones, incluyendo mensajes desde la página de contacto público y la guía de usuario.

## Tablas
- `notificaciones`
- `mensajes_publicos`

## Casos de Uso
1. Leer Guía de Usuario
2. Recibir notificaciones relevantes
3. Enviar mensajes desde contacto público
4. Marcar notificaciones como leídas
5. Listar mensajes de contacto (admin)

## Archivos Actuales del Proyecto (a reorganizar)

### Modelos
- `database.py`: Clases `Notificacion`, `MensajePublico`

### Rutas/Endpoints
- `main.py`:
  - POST `/public/contacto` - Enviar mensaje de contacto

- `rutas_usuario.py`:
  - GET `/usuario/notificaciones` - Listar notificaciones
  - PUT `/usuario/notificaciones/{id}/leer` - Marcar como leída
  - PUT `/usuario/notificaciones/leer-todas` - Marcar todas como leídas
  - GET `/usuario/notificaciones/no-leidas/count` - Contar no leídas

- `rutas_desarrollador.py`:
  - GET `/desarrollador/notificaciones` - Listar notificaciones
  - PUT `/desarrollador/notificaciones/{id}/leer` - Marcar como leída
  - PUT `/desarrollador/notificaciones/leer-todas` - Marcar todas como leídas
  - GET `/desarrollador/notificaciones/no-leidas/count` - Contar no leídas

- `admin_routes.py` (posiblemente):
  - GET `/admin/mensajes` - Listar mensajes de contacto

### Servicios/Utilidades
- Ninguno específico (lógica simple en routes)

### Scripts
- Ninguno específico

## Estructura Propuesta (futura refactorización)

```
soporte/
├── __init__.py
├── models.py          # Notificacion, MensajePublico
├── routes.py          # Endpoints de notificaciones y contacto
├── services.py        # Lógica de negocio (crear notificaciones, enviar emails)
├── schemas.py         # DTOs para soporte
└── tests/
    └── test_notifications.py
```

## Dependencias
- **De otros dominios**: Usuarios (destinatario de notificaciones)
- **Hacia otros dominios**: Puede enviar notificaciones a cualquier dominio

## Notas
Este dominio es transversal - puede ser invocado por otros dominios para enviar notificaciones (ej: nueva venta, nueva review).
Posible integración futura con servicios de email (SendGrid, AWS SES).
