# Dominio: USUARIOS

## Responsabilidad
Se encarga de todo lo relacionado con los usuarios y sus permisos, así como la autenticación (inicio y cierre de sesión).

## Tablas
- `usuarios`
- `roles`
- `logs_sesiones`

## Casos de Uso
1. Registrar Desarrollador / Usuario
2. Iniciar Sesión
3. Cerrar Sesión
4. Gestionar roles y permisos

## Archivos Actuales del Proyecto (a reorganizar)

### Modelos
- `database.py`: Clases `User`, `Rol`, `LogSesion`

### Rutas/Endpoints
- `rutas_usuario.py`: 
  - POST `/usuario/auth/register`
  - POST `/usuario/auth/login`
- `rutas_desarrollador.py`:
  - POST `/desarrollador/auth/register`
  - POST `/desarrollador/auth/login`

### Servicios/Utilidades
- `auth.py`: Funciones de autenticación (hash de contraseñas, JWT)

### Scripts
- Ninguno específico

## Estructura Propuesta (futura refactorización)

```
usuarios/
├── __init__.py
├── models.py          # User, Rol, LogSesion
├── routes.py          # Endpoints de autenticación
├── services.py        # Lógica de negocio (registro, login, logout)
├── schemas.py         # DTOs para usuarios
└── tests/
    └── test_auth.py
```

## Dependencias
- **De otros dominios**: Ninguna
- **Hacia otros dominios**: Otros dominios necesitan autenticación

## Notas
Este es el dominio base del sistema. Todos los demás dominios dependen de la autenticación de usuarios.
