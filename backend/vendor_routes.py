from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from database import get_db, User, App, Payment, Review
from schemas import (
    UserRegisterDTO, UserLoginDTO, UserResponse,
    AppCreateDTO, AppUpdateDTO, AppResponse,
    PaymentResponse, PaymentUpdateDTO,
    ReviewResponse, StatsResponse,
    RecommendationRequest, RecommendationsResponse, AppRecommendation
)
from auth import get_password_hash, verify_password, create_access_token, verify_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from datetime import timedelta

router = APIRouter(prefix="/vendor", tags=["vendor"])
security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    user_id = verify_token(credentials.credentials)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/auth/register", response_model=UserResponse)
def register_vendor(user_data: UserRegisterDTO, db: Session = Depends(get_db)):
    # Verificar si el correo ya existe
    existing_user = db.query(User).filter(User.correo == user_data.correo).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Correo ya registrado")
    
    # Crear nuevo usuario vendedor
    hashed_password = get_password_hash(user_data.contrasena)
    new_user = User(
        correo=user_data.correo,
        nombre=user_data.nombre,
        contrasena=hashed_password,
        role="vendor"
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Crear token
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(new_user.id)}, expires_delta=access_token_expires
    )
    
    return UserResponse(
        id=new_user.id,
        correo=new_user.correo,
        nombre=new_user.nombre,
        token=access_token
    )

@router.post("/auth/login", response_model=UserResponse)
def login_vendor(login_data: UserLoginDTO, db: Session = Depends(get_db)):
    user = db.query(User).filter(
        User.correo == login_data.correo,
        User.role == "vendor"
    ).first()
    
    if not user or not verify_password(login_data.contrasena, user.contrasena):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrectos"
        )
    
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )
    
    return UserResponse(
        id=user.id,
        correo=user.correo,
        nombre=user.nombre,
        token=access_token
    )

# CRUD Apps
@router.post("/apps", response_model=AppResponse)
def create_app(app_data: AppCreateDTO, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    new_app = App(
        name=app_data.name,
        description=app_data.description,
        category=app_data.category,
        app_url=app_data.app_url,
        owner_id=current_user.id,
        cover_image=app_data.cover_image,
        price=app_data.price,
        demo_url=app_data.demo_url,
        credentials_template=app_data.credentials_template
    )
    
    db.add(new_app)
    db.commit()
    db.refresh(new_app)
    
    return AppResponse(
        id=new_app.id,
        name=new_app.name,
        description=new_app.description,
        category=new_app.category,
        app_url=new_app.app_url,
        owner_id=new_app.owner_id,
        cover_image=new_app.cover_image,
        price=new_app.price,
        demo_url=new_app.demo_url
    )

@router.get("/apps", response_model=List[AppResponse])
def get_vendor_apps(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    apps = db.query(App).filter(App.owner_id == current_user.id).all()
    return [
        AppResponse(
            id=app.id,
            name=app.name,
            description=app.description,
            category=app.category,
            app_url=app.app_url,
            owner_id=app.owner_id,
            cover_image=app.cover_image,
            price=app.price,
            demo_url=app.demo_url
        )
        for app in apps
    ]

@router.put("/apps/{app_id}", response_model=AppResponse)
def update_app(app_id: int, app_data: AppUpdateDTO, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    app = db.query(App).filter(App.id == app_id, App.propietario_id == current_user.id).first()
    if not app:
        raise HTTPException(status_code=404, detail="App no encontrada")
    
    app.nombre = app_data.nombre
    app.descripcion = app_data.descripcion
    app.url_aplicacion = app_data.url_aplicacion
    app.imagen_portada = app_data.imagen_portada
    if app_data.precio is not None:
        app.precio = app_data.precio
    if app_data.url_video is not None:
        app.url_video = app_data.url_video
    if app_data.plantilla_credenciales is not None:
        app.plantilla_credenciales = app_data.plantilla_credenciales
    
    db.commit()
    db.refresh(app)
    
    # Obtener la categoría
    categoria_nombre = app.categoria_obj.nombre if app.categoria_obj else "Sin categoría"
    
    return AppResponse(
        id=app.id,
        nombre=app.nombre,
        descripcion=app.descripcion,
        categoria=categoria_nombre,
        url_aplicacion=app.url_aplicacion,
        propietario_id=app.propietario_id,
        imagen_portada=app.imagen_portada,
        precio=app.precio,
        url_video=app.url_video
    )

@router.delete("/apps/{app_id}")
def delete_app(app_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    app = db.query(App).filter(App.id == app_id, App.propietario_id == current_user.id).first()
    if not app:
        raise HTTPException(status_code=404, detail="App no encontrada")
    
    db.delete(app)
    db.commit()
    
    return {"message": "App eliminada correctamente"}

@router.get("/apps/{app_id}/stats", response_model=StatsResponse)
def get_app_stats(app_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    app = db.query(App).filter(App.id == app_id, App.propietario_id == current_user.id).first()
    if not app:
        raise HTTPException(status_code=404, detail="App no encontrada")
    
    # Calcular estadísticas
    reviews_count = db.query(Review).filter(Review.aplicacion_id == app_id).count()
    avg_rating = db.query(func.avg(Review.calificacion)).filter(Review.aplicacion_id == app_id).scalar() or 0
    confirmed_payments = db.query(Payment).filter(
        Payment.aplicacion_id == app_id, 
        Payment.estado == "confirmado"
    ).count()
    
    # Calcular ingresos reales basados en el precio de la app
    total_pagado = confirmed_payments * app.precio
    
    return StatsResponse(
        descargas=confirmed_payments,
        resenas=reviews_count,
        calificacion_promedio=float(avg_rating),
        pagos_recibidos=float(total_pagado)
    )

@router.get("/apps/{app_id}/reviews", response_model=List[ReviewResponse])
def get_app_reviews(app_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    app = db.query(App).filter(App.id == app_id, App.owner_id == current_user.id).first()
    if not app:
        raise HTTPException(status_code=404, detail="App no encontrada")
    
    reviews = db.query(Review).filter(Review.app_id == app_id).all()
    return [
        ReviewResponse(
            id=review.id,
            app_id=review.app_id,
            user_id=review.user_id,
            rating=review.rating,
            comment=review.comment
        )
        for review in reviews
    ]

# Pagos
@router.get("/payments", response_model=List[PaymentResponse])
def get_vendor_payments(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Obtener pagos de todas las apps del vendedor
    vendor_apps = db.query(App).filter(App.owner_id == current_user.id).all()
    app_ids = [app.id for app in vendor_apps]
    
    payments = db.query(Payment).filter(Payment.app_id.in_(app_ids)).all()
    return [
        PaymentResponse(
            id=payment.id,
            app_id=payment.app_id,
            buyer_id=payment.buyer_id,
            status=payment.status,
            qr_code=payment.qr_code
        )
        for payment in payments
    ]

@router.patch("/payments/{payment_id}", response_model=PaymentResponse)
def update_payment_status(payment_id: int, payment_data: PaymentUpdateDTO, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Verificar que el pago pertenece a una app del vendedor
    payment = db.query(Payment).join(App).filter(
        Payment.id == payment_id,
        App.owner_id == current_user.id
    ).first()
    
    if not payment:
        raise HTTPException(status_code=404, detail="Pago no encontrado")
    
    payment.status = payment_data.status
    db.commit()
    db.refresh(payment)
    
    return PaymentResponse(
        id=payment.id,
        app_id=payment.app_id,
        buyer_id=payment.buyer_id,
        status=payment.status,
        qr_code=payment.qr_code
    )

# Recomendaciones ML (simuladas)
@router.post("/recommendations", response_model=RecommendationsResponse)
def get_vendor_recommendations(request: RecommendationRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Simulación de recomendaciones ML
    mock_ideas = [
        "Sugerencia de app de productividad",
        "Idea de app de finanzas personales",
        "App de seguimiento de salud",
        "Herramienta de gestión de tareas"
    ]
    
    return RecommendationsResponse(
        recommendations=[
            AppRecommendation(
                app_id=i,
                name=idea,
                app_url=f"https://example.com/idea-{i}"
            )
            for i, idea in enumerate(mock_ideas, 1)
        ]
    )

# Mis Ventas - Lista completa de apps vendidas
@router.get("/sales")
def get_vendor_sales(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Obtener todas las ventas del vendedor (apps compradas por buyers)"""
    # Obtener todas las apps del vendedor
    vendor_apps = db.query(App).filter(App.owner_id == current_user.id).all()
    
    sales_list = []
    total_revenue = 0
    total_sales_count = 0
    
    for app in vendor_apps:
        # Obtener pagos confirmados para esta app
        confirmed_payments = db.query(Payment).filter(
            Payment.app_id == app.id,
            Payment.status == "confirmed"
        ).all()
        
        # Crear una entrada por cada venta (pago confirmado)
        for payment in confirmed_payments:
            buyer = db.query(User).filter(User.id == payment.buyer_id).first()
            if buyer:
                sales_list.append({
                    "app_id": app.id,
                    "app_name": app.name,
                    "buyer_id": buyer.id,
                    "buyer_name": buyer.nombre,
                    "buyer_email": buyer.correo,
                    "purchase_date": payment.created_at.isoformat(),  # Formato ISO para JavaScript
                    "price": app.price
                })
                total_revenue += app.price
                total_sales_count += 1
    
    return {
        "total_apps": len(vendor_apps),
        "total_sales": total_sales_count,
        "total_revenue": total_revenue,
        "sales": sales_list
    }