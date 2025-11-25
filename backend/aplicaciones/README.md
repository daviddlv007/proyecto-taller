# Dominio: APLICACIONES

## Responsabilidad
Maneja la creación, organización y visualización de aplicaciones, así como la interacción de los usuarios con ellas (reseñas y favoritos).

## Tablas
- `aplicaciones`
- `categorias`
- `resenas`
- `favoritos`

## Casos de Uso
1. Gestionar Apps (CRUD para desarrolladores)
2. Explorar Apps (listado y búsqueda para usuarios)
3. Leer Apps Compradas
4. Leer Dashboard (estadísticas de apps)
5. Leer Recomendaciones Inteligentes (ML)
6. Gestionar Favoritos
7. Crear y Leer Reseñas

## Archivos Actuales del Proyecto (a reorganizar)

### Modelos
- `database.py`: Clases `App`, `Categoria`, `Review`, `Favorito`

### Rutas/Endpoints
- `rutas_desarrollador.py`:
  - POST `/desarrollador/apps` - Crear app
  - GET `/desarrollador/apps` - Listar mis apps
  - GET `/desarrollador/apps/{id}` - Obtener app
  - PUT `/desarrollador/apps/{id}` - Actualizar app
  - DELETE `/desarrollador/apps/{id}` - Eliminar app
  - GET `/desarrollador/apps/{id}/stats` - Estadísticas de app
  - GET `/desarrollador/apps/{id}/reviews` - Reviews de app

- `rutas_usuario.py`:
  - GET `/usuario/apps` - Explorar apps
  - POST `/usuario/reviews` - Crear review
  - GET `/usuario/reviews` - Mis reviews
  - POST `/usuario/favoritos/{app_id}` - Agregar favorito
  - DELETE `/usuario/favoritos/{app_id}` - Quitar favorito
  - GET `/usuario/favoritos` - Listar favoritos
  - GET `/usuario/favoritos/check/{app_id}` - Verificar si es favorito

- `ml_endpoints.py`:
  - POST `/ml/recommendations` - Obtener recomendaciones
  - POST `/ml/price-suggestions` - Sugerencias de precios

- `ai_search_routes.py`:
  - POST `/search/ai-search` - Búsqueda con IA

### Servicios/Utilidades
- `ml_models/recommender.py`: Sistema de recomendaciones
- `ml_models/price_optimizer.py`: Optimización de precios

### Scripts
- `register_demo_calc.py`: Registrar app demo
- `verify_calculator.py`: Verificar app calculadora

## Estructura Propuesta (futura refactorización)

```
aplicaciones/
├── __init__.py
├── models.py          # App, Categoria, Review, Favorito
├── routes.py          # Endpoints de apps
├── services.py        # Lógica de negocio (CRUD, búsqueda, estadísticas)
├── schemas.py         # DTOs para apps
├── ml/
│   ├── recommender.py
│   └── price_optimizer.py
└── tests/
    └── test_apps.py
```

## Dependencias
- **De otros dominios**: Usuarios (propietario de apps, autores de reviews)
- **Hacia otros dominios**: Ventas (apps se venden)

## Notas
Este es el dominio central del sistema, donde se gestiona el catálogo de aplicaciones.
