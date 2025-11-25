# 🧪 Guía de Pruebas - Nuevas Funcionalidades

## 📋 Preparación
Primero ejecuta el reset completo desde la página de login (botón "Limpiar, Poblar y Entrenar DB") o manualmente:
```bash
curl -X POST https://api.software2dlv.duckdns.org/admin/reset-all
```

Esto creará datos de prueba incluyendo las 4 nuevas funcionalidades.

---

## 1. ⭐ FAVORITOS

### Registrar y hacer login
```bash
# Registrar nuevo usuario
curl -X POST https://api.software2dlv.duckdns.org/usuario/auth/register \
  -H "Content-Type: application/json" \
  -d '{"nombre": "Test User", "correo": "test@example.com", "contrasena": "test123"}'

# Login (guarda el token que devuelve)
curl -X POST https://api.software2dlv.duckdns.org/usuario/auth/login \
  -H "Content-Type: application/json" \
  -d '{"correo": "test@example.com", "contrasena": "test123"}'
```

### Agregar app a favoritos
```bash
# Reemplaza TOKEN con el token que obtuviste
TOKEN="tu_token_aqui"

# Agregar app 183 (CalculadoraPro) a favoritos
curl -X POST "https://api.software2dlv.duckdns.org/usuario/favoritos/183" \
  -H "Authorization: Bearer $TOKEN"

# Respuesta esperada:
# {"message":"Aplicación agregada a favoritos","favorito_id":X}
```

### Ver tus favoritos
```bash
curl -X GET "https://api.software2dlv.duckdns.org/usuario/favoritos" \
  -H "Authorization: Bearer $TOKEN"

# Debería devolver la lista de apps que marcaste como favoritas
```

### Verificar si una app es favorita
```bash
curl -X GET "https://api.software2dlv.duckdns.org/usuario/favoritos/check/183" \
  -H "Authorization: Bearer $TOKEN"

# Respuesta: {"es_favorito":true}
```

### Eliminar de favoritos
```bash
curl -X DELETE "https://api.software2dlv.duckdns.org/usuario/favoritos/183" \
  -H "Authorization: Bearer $TOKEN"

# Respuesta: {"message":"Aplicación eliminada de favoritos"}
```

---

## 2. 🔔 NOTIFICACIONES

### Notificaciones Automáticas
El sistema crea notificaciones automáticamente en estos eventos críticos:
- ✅ **Compra exitosa**: Cuando completas un pago con Stripe
- 🔄 Futuras: Nuevas apps, actualizaciones, mensajes de soporte

### Ver notificaciones (Usuario comprador)
```bash
# Login como usuario de prueba
curl -X POST https://api.software2dlv.duckdns.org/usuario/auth/login \
  -H "Content-Type: application/json" \
  -d '{"correo": "comprador@test.com", "contrasena": "password"}'

# Obtener notificaciones
curl -X GET "https://api.software2dlv.duckdns.org/usuario/notificaciones/" \
  -H "Authorization: Bearer $TOKEN"

# Verás notificaciones de tipo:
# - compra_exitosa
# - nueva_app
# - actualizacion
# - mensaje_sistema
```

### Marcar notificación como leída
```bash
# Reemplaza 1 con el ID de la notificación
curl -X PUT "https://api.software2dlv.duckdns.org/usuario/notificaciones/1/leer" \
  -H "Authorization: Bearer $TOKEN"

# Respuesta: {"message":"Notificación marcada como leída"}
```

### Notificaciones para desarrolladores
```bash
# Login como desarrollador
curl -X POST https://api.software2dlv.duckdns.org/desarrollador/auth/login \
  -H "Content-Type: application/json" \
  -d '{"correo": "dev@test.com", "contrasena": "password"}'

# Ver notificaciones
curl -X GET "https://api.software2dlv.duckdns.org/desarrollador/notificaciones/" \
  -H "Authorization: Bearer $DEV_TOKEN"
```

---

## 3. 💬 MENSAJES PÚBLICOS (Contacto)

### Enviar mensaje desde página pública
```bash
curl -X POST "https://api.software2dlv.duckdns.org/public/contacto" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Juan Pérez",
    "correo": "juan@example.com",
    "asunto": "Consulta sobre integración",
    "mensaje": "Hola, me gustaría saber más sobre cómo integrar mi aplicación."
  }'

# Respuesta esperada:
# {"message":"Mensaje enviado exitosamente","id":X}
```

### Verificar en la base de datos
```bash
# Conectarse al contenedor de PostgreSQL
docker exec appswap-postgres-prod psql -U appswap -d appswap_db \
  -c "SELECT id, nombre, correo, asunto, fecha FROM mensajes_publicos ORDER BY fecha DESC LIMIT 5;"

# Deberías ver tu mensaje recién enviado
```

---

## 4. 📊 LOGS DE SESIÓN

Los logs se crean automáticamente en cada login/logout. Para verificarlos:

### Ver logs de un usuario
```bash
# Conectarse a la base de datos
docker exec appswap-postgres-prod psql -U appswap -d appswap_db \
  -c "SELECT u.nombre, l.accion, l.fecha 
      FROM logs_sesiones l 
      JOIN usuarios u ON l.usuario_id = u.id 
      WHERE u.correo = 'comprador@test.com' 
      ORDER BY l.fecha DESC 
      LIMIT 10;"

# Verás el historial de login/logout del usuario
```

### Ver estadísticas generales
```bash
docker exec appswap-postgres-prod psql -U appswap -d appswap_db \
  -c "SELECT accion, COUNT(*) as total 
      FROM logs_sesiones 
      GROUP BY accion;"

# Resultado ejemplo:
#  accion | total
# --------+-------
#  login  | 150
#  logout | 83
```

---

## 🌐 Pruebas desde el navegador

1. **Favoritos**: 
   - Accede a https://software2dlv.duckdns.org
   - Login como `comprador@test.com` / `password`
   - Ve a "Aplicaciones"
   - Haz clic en el icono de corazón de cualquier app
   - Ve a tu página de "Favoritos"

2. **Notificaciones**:
   - En cualquier página, verás el ícono de campana en la barra superior
   - Haz clic para ver tus notificaciones
   - Marca algunas como leídas

3. **Contacto**:
   - Ve a https://software2dlv.duckdns.org/contact
   - Llena el formulario y envía un mensaje
   - Verifica que se guardó en la BD con el comando SQL de arriba

4. **Logs**:
   - Se crean automáticamente al hacer login/logout
   - Verifica con los comandos SQL de arriba

---

## ✅ Verificación completa

### Test rápido de compra y notificación
1. Accede a https://software2dlv.duckdns.org
2. Login como `comprador@test.com` / `password`
3. Ve a "Aplicaciones" y selecciona cualquier app
4. Completa el pago (usa tarjeta de prueba: 4242 4242 4242 4242)
5. **Verifica la notificación**: Haz clic en el ícono de campana (arriba derecha)
6. Deberías ver: "Has comprado [App] exitosamente"

### Verificar datos en BD

```bash
docker exec appswap-postgres-prod psql -U appswap -d appswap_db << EOF
SELECT 'Favoritos' as tabla, COUNT(*) as total FROM favoritos
UNION ALL
SELECT 'Logs Sesión', COUNT(*) FROM logs_sesiones
UNION ALL
SELECT 'Notificaciones', COUNT(*) FROM notificaciones
UNION ALL
SELECT 'Mensajes Públicos', COUNT(*) FROM mensajes_publicos;
EOF
```

Deberías ver números > 0 en todas las tablas.

---

## 🎯 URLs Importantes

- **Marketplace**: https://software2dlv.duckdns.org
- **API**: https://api.software2dlv.duckdns.org
- **Calculadora Demo**: https://software2dlv.duckdns.org/demo-calc/
- **Documentación API**: https://api.software2dlv.duckdns.org/docs

---

## 👤 Usuarios de prueba

| Correo | Contraseña | Rol |
|--------|------------|-----|
| comprador@test.com | password | Usuario/Comprador |
| dev@test.com | password | Desarrollador |

Ambos usuarios tienen datos de prueba precar gados después de ejecutar el reset completo.
