# Dominio: VENTAS

## Responsabilidad
Se encarga de los pagos realizados por los usuarios y del historial de ventas de aplicaciones, incluyendo información necesaria para análisis y optimización de precios.

## Tablas
- `pagos`
- `historial_precios` (si existe)

## Casos de Uso
1. Procesar Pagos (Stripe Checkout)
2. Confirmar Compras
3. Leer Historial de Ventas
4. Optimizar Precios con ML
5. Generar Estadísticas de Ventas

## Archivos Actuales del Proyecto (a reorganizar)

### Modelos
- `database.py`: Clase `Payment`

### Rutas/Endpoints
- `stripe_routes.py`:
  - POST `/payments/create-checkout-session` - Crear sesión de pago
  - POST `/payments/webhook` - Webhook de Stripe
  - GET `/payments/success` - Página de éxito
  - GET `/payments/cancel` - Página de cancelación

- `rutas_desarrollador.py`:
  - GET `/desarrollador/sales` - Historial de ventas

- `rutas_usuario.py`:
  - GET `/usuario/purchases` - Mis compras

- `buyer_routes.py`:
  - POST `/buyer/purchase` - Crear compra
  - GET `/buyer/purchases` - Listar compras

- `ml_endpoints.py`:
  - POST `/ml/price-suggestions` - Sugerencias de precios basadas en ventas

### Servicios/Utilidades
- `ml_models/price_optimizer.py`: Optimización de precios basada en ventas

### Scripts
- Ninguno específico

## Estructura Propuesta (futura refactorización)

```
ventas/
├── __init__.py
├── models.py          # Payment, HistorialPrecios
├── routes.py          # Endpoints de pagos y ventas
├── services.py        # Lógica de negocio (procesar pagos, estadísticas)
├── schemas.py         # DTOs para pagos
├── stripe_service.py  # Integración con Stripe
└── tests/
    └── test_payments.py
```

## Dependencias
- **De otros dominios**: 
  - Usuarios (comprador)
  - Aplicaciones (aplicación vendida)
- **Hacia otros dominios**: Notificaciones (notificar nueva venta)

## Notas
Integración crítica con Stripe para procesamiento de pagos. Requiere manejo seguro de webhooks y credenciales.
