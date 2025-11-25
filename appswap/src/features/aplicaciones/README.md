# Feature: APLICACIONES

## Responsabilidad
Gestión y exploración de aplicaciones, reseñas y favoritos.

## Componentes Principales

### Para Usuarios (Compradores)
- `usuario/Apps.tsx` - Explorar aplicaciones
- `usuario/BuyerAppCard.tsx` - Card de aplicación con favoritos
- `usuario/Favorites.tsx` - Lista de favoritos
- `usuario/Reviews.tsx` - Gestión de reseñas
- `usuario/Recommendations.tsx` - Recomendaciones ML

### Para Desarrolladores
- `desarrollador/apps/` - Gestión completa de apps
  - `AppsList.tsx` - Lista de mis apps
  - `AppForm.tsx` - Crear/editar app
  - `AppCard.tsx` - Card de app
  - `AppDetailsModal.tsx` - Detalles de app
  - `AppReviewsModal.tsx` - Ver reseñas
  - `AppStatsModal.tsx` - Estadísticas
  - `AppEmbedModal.tsx` - Código embed
  - `ConfirmDeleteModal.tsx` - Confirmar eliminación

## Casos de Uso
1. Explorar catálogo de aplicaciones
2. Buscar apps (normal y con IA)
3. Ver detalles y demos de apps
4. Agregar/quitar favoritos
5. Crear y leer reseñas
6. Gestionar mis apps (desarrollador)
7. Ver estadísticas de apps

## APIs Utilizadas
- GET `/usuario/apps` - Explorar apps
- GET `/usuario/favoritos` - Listar favoritos
- POST `/usuario/favoritos/{id}` - Agregar favorito
- DELETE `/usuario/favoritos/{id}` - Quitar favorito
- POST `/usuario/reviews` - Crear reseña
- GET `/desarrollador/apps` - Mis apps
- POST `/desarrollador/apps` - Crear app
- PUT `/desarrollador/apps/{id}` - Actualizar app
- DELETE `/desarrollador/apps/{id}` - Eliminar app

## Estructura Actual
Los archivos están distribuidos en:
- `features/usuario/` - Componentes de usuario
- `features/desarrollador/apps/` - Componentes de desarrollador

## Migración Sugerida
Mover a:
```
aplicaciones/
├── usuario/
│   ├── Apps.tsx
│   ├── BuyerAppCard.tsx
│   ├── Favorites.tsx
│   └── Reviews.tsx
├── desarrollador/
│   ├── AppsList.tsx
│   ├── AppForm.tsx
│   └── ...
└── README.md
```
