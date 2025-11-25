# Feature: USUARIOS

## Responsabilidad
Manejo de autenticación, registro e inicio de sesión de usuarios.

## Componentes Actuales
- `auth/Login.tsx` - Formulario de inicio de sesión
- `auth/Register.tsx` - Formulario de registro
- `auth/routes.tsx` - Rutas de autenticación

## Casos de Uso
1. Registrarse como usuario o desarrollador
2. Iniciar sesión
3. Cerrar sesión
4. Gestión de sesiones (JWT tokens)

## APIs Utilizadas
- POST `/usuario/auth/register`
- POST `/usuario/auth/login`
- POST `/desarrollador/auth/register`
- POST `/desarrollador/auth/login`

## Estructura
```
usuarios/
├── auth/
│   ├── Login.tsx
│   ├── Register.tsx
│   └── routes.tsx
└── README.md
```

## Dependencias
- `AuthContext.tsx` (contexts)
- `api.ts` (services)
