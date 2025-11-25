# Feature: VENTAS

## Responsabilidad
Gestión de pagos, compras y análisis de ventas.

## Componentes Principales

### Para Usuarios
- `usuario/Purchases.tsx` - Mis compras
- `usuario/PaymentSuccess.tsx` - Página de éxito de pago
- `usuario/PaymentCancel.tsx` - Página de pago cancelado

### Para Desarrolladores
- `desarrollador/Sales.tsx` - Historial de ventas
- `desarrollador/PriceSuggestions.tsx` - Optimización de precios ML
- `desarrollador/payments/PaymentsList.tsx` - Lista de pagos recibidos

## Casos de Uso
1. Procesar compra (Stripe Checkout)
2. Ver mis compras como usuario
3. Ver historial de ventas como desarrollador
4. Optimizar precios con ML
5. Analizar estadísticas de ventas

## APIs Utilizadas
- POST `/payments/create-checkout-session` - Iniciar pago
- POST `/payments/webhook` - Webhook Stripe
- GET `/usuario/purchases` - Mis compras
- GET `/desarrollador/sales` - Mis ventas
- POST `/ml/price-suggestions` - Sugerencias de precios

## Estructura Actual
Los archivos están distribuidos en:
- `features/usuario/` - Componentes de compras
- `features/desarrollador/` - Componentes de ventas

## Migración Sugerida
Mover a:
```
ventas/
├── usuario/
│   ├── Purchases.tsx
│   ├── PaymentSuccess.tsx
│   └── PaymentCancel.tsx
├── desarrollador/
│   ├── Sales.tsx
│   ├── PriceSuggestions.tsx
│   └── PaymentsList.tsx
└── README.md
```

## Dependencias Críticas
- Stripe (procesamiento de pagos)
- `stripe_routes.py` (backend)
