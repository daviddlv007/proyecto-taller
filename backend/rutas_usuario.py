from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db, User, App, Payment, Review, Rol, Categoria, Favorito, Notificacion
from schemas import (
    UserRegisterDTO, UserLoginDTO, UserResponse,
    AppResponse, AppsListResponse,
    PaymentCreateDTO, PaymentResponse,
    ReviewCreateDTO, ReviewResponse,
    RecommendationRequest, RecommendationsResponse, AppRecommendation,
    PurchaseResponse, PurchasesListResponse
)
from auth import get_password_hash, verify_password, create_access_token, verify_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from datetime import timedelta, datetime

router = APIRouter(prefix="/usuario", tags=["usuario"])
security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    user_id = verify_token(credentials.credentials)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user

@router.post("/auth/register", response_model=UserResponse)
def register_usuario(user_data: UserRegisterDTO, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.correo == user_data.correo).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Correo ya registrado")
    
    rol_usuario = db.query(Rol).filter(Rol.nombre == "usuario").first()
    if not rol_usuario:
        rol_usuario = Rol(nombre="usuario")
        db.add(rol_usuario)
        db.flush()
    
    hashed_password = get_password_hash(user_data.contrasena)
    new_user = User(
        correo=user_data.correo,
        nombre=user_data.nombre,
        contrasena=hashed_password,
        rol_id=rol_usuario.id
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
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
def login_usuario(login_data: UserLoginDTO, db: Session = Depends(get_db)):
    rol_usuario = db.query(Rol).filter(Rol.nombre == "usuario").first()
    if not rol_usuario:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Correo o contrasena incorrectos")
    
    user = db.query(User).filter(
        User.correo == login_data.correo,
        User.rol_id == rol_usuario.id
    ).first()
    
    if not user or not verify_password(login_data.contrasena, user.contrasena):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contrasena incorrectos"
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

@router.get("/apps", response_model=AppsListResponse)
def get_all_apps(db: Session = Depends(get_db)):
    apps = db.query(App).all()
    return AppsListResponse(
        aplicaciones=[
            AppResponse(
                id=app.id,
                nombre=app.nombre,
                descripcion=app.descripcion,
                categoria=app.categoria_obj.nombre,
                url_aplicacion=app.url_aplicacion,
                imagen_portada=app.imagen_portada,
                precio=app.precio,
                url_video=app.url_video
            )
            for app in apps
        ]
    )

@router.get("/apps/{app_id}/execute")
def execute_app(app_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    app = db.query(App).filter(App.id == app_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="Aplicacion no encontrada")
    
    # Generar token de ejecucion (simulado)
    access_token = create_access_token(data={"sub": str(current_user.id), "app_id": app_id})
    
    return {
        "url": app.url_aplicacion,
        "token": access_token
    }

@router.post("/payments", response_model=PaymentResponse)
def create_payment(payment_data: PaymentCreateDTO, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Verificar que la app existe
    app = db.query(App).filter(App.id == payment_data.aplicacion_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="Aplicacion no encontrada")
    
    # Verificar si ya compro esta app
    existing_payment = db.query(Payment).filter(
        Payment.aplicacion_id == payment_data.aplicacion_id,
        Payment.comprador_id == current_user.id,
        Payment.estado == "confirmado"
    ).first()
    
    if existing_payment:
        raise HTTPException(status_code=400, detail="Ya has comprado esta aplicacion")
    
    # Generar credenciales automaticamente
    import json
    credentials_dict = {
        "username": f"user_{current_user.id}_{payment_data.aplicacion_id}",
        "password": f"pass_{payment_data.codigo_qr[-8:]}",
        "app_id": payment_data.aplicacion_id,
        "buyer_id": current_user.id
    }
    credentials_json = json.dumps(credentials_dict)
    
    # Crear nuevo pago (auto-confirmado)
    new_payment = Payment(
        aplicacion_id=payment_data.aplicacion_id,
        comprador_id=current_user.id,
        codigo_qr=payment_data.codigo_qr,
        estado="confirmado",  # Auto-confirmado
        credenciales=credentials_json
    )
    
    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)
    
    return PaymentResponse(
        id=new_payment.id,
        aplicacion_id=new_payment.aplicacion_id,
        comprador_id=new_payment.comprador_id,
        estado=new_payment.estado,
        codigo_qr=new_payment.codigo_qr,
        credenciales=new_payment.credenciales
    )

@router.get("/payments", response_model=List[PurchaseResponse])
def get_usuario_payments(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Hacer JOIN con la tabla apps para obtener toda la informacion
    payments = db.query(Payment, App).join(App, Payment.aplicacion_id == App.id).filter(
        Payment.comprador_id == current_user.id,
        Payment.estado == "confirmado"
    ).all()
    
    return [
        PurchaseResponse(
            id=payment.id,
            aplicacion_id=payment.aplicacion_id,
            nombre_aplicacion=app.nombre,
            categoria_aplicacion=app.categoria_obj.nombre,
            descripcion_aplicacion=app.descripcion,
            url_aplicacion=app.url_aplicacion,
            imagen_portada=app.imagen_portada,
            precio=app.precio,
            credenciales=payment.credenciales,
            fecha_compra=str(payment.fecha_creacion) if hasattr(payment, 'fecha_creacion') else ""
        )
        for payment, app in payments
    ]

@router.post("/recommendations", response_model=List[AppResponse])
def get_usuario_recommendations(request: RecommendationRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Obtener apps aleatorias como recomendaciones (simulacion de ML)
    apps = db.query(App).limit(6).all()
    
    return [
        AppResponse(
            id=app.id,
            nombre=app.nombre,
            descripcion=app.descripcion,
            categoria=app.categoria_obj.nombre,
            url_aplicacion=app.url_aplicacion,
            propietario_id=app.propietario_id,
            imagen_portada=app.imagen_portada,
            precio=app.precio,
            url_video=app.url_video
        )
        for app in apps
    ]

@router.post("/reviews", response_model=ReviewResponse)
def create_review(review_data: ReviewCreateDTO, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Verificar que la app existe
    app = db.query(App).filter(App.id == review_data.aplicacion_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="Aplicacion no encontrada")
    
    # Verificar que el usuario no ha dejado ya una review para esta app
    existing_review = db.query(Review).filter(
        Review.aplicacion_id == review_data.aplicacion_id,
        Review.autor_id == current_user.id
    ).first()
    
    if existing_review:
        raise HTTPException(status_code=400, detail="Ya has dejado una resena para esta aplicacion")
    
    # Crear nueva review
    new_review = Review(
        aplicacion_id=review_data.aplicacion_id,
        autor_id=current_user.id,
        calificacion=review_data.calificacion,
        comentario=review_data.comentario
    )
    
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    
    return ReviewResponse(
        id=new_review.id,
        aplicacion_id=new_review.aplicacion_id,
        autor_id=new_review.autor_id,
        calificacion=new_review.calificacion,
        comentario=new_review.comentario
    )

@router.get("/reviews", response_model=List[ReviewResponse])
def get_my_reviews(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    reviews = db.query(Review).filter(Review.autor_id == current_user.id).all()
    return [
        ReviewResponse(
            id=review.id,
            aplicacion_id=review.aplicacion_id,
            autor_id=review.autor_id,
            calificacion=review.calificacion,
            comentario=review.comentario
        )
        for review in reviews
    ]

@router.get("/purchases", response_model=PurchasesListResponse)
def get_usuario_purchases(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Hacer JOIN con la tabla apps para obtener toda la informacion
    payments = db.query(Payment, App).join(App, Payment.aplicacion_id == App.id).filter(
        Payment.comprador_id == current_user.id,
        Payment.estado == "confirmado"
    ).all()
    
    purchases = []
    for payment, app in payments:
        purchases.append(
            PurchaseResponse(
                id=payment.id,
                aplicacion_id=app.id,
                nombre_aplicacion=app.nombre,
                categoria_aplicacion=app.categoria_obj.nombre,
                descripcion_aplicacion=app.descripcion,
                url_aplicacion=app.url_aplicacion,
                imagen_portada=app.imagen_portada,
                precio=app.precio,
                credenciales=payment.credenciales,
                fecha_compra=payment.fecha_creacion.strftime("%Y-%m-%d %H:%M:%S") if hasattr(payment, 'fecha_creacion') else ""
            )
        )
    
    return PurchasesListResponse(compras=purchases)

# ==========================================
# ENDPOINTS DE FAVORITOS
# ==========================================

@router.post("/favoritos/{app_id}")
def add_favorito(app_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Agregar una aplicación a favoritos"""
    # Verificar que la app existe
    app = db.query(App).filter(App.id == app_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="Aplicación no encontrada")
    
    # Verificar si ya existe en favoritos
    existing_favorito = db.query(Favorito).filter(
        Favorito.usuario_id == current_user.id,
        Favorito.aplicacion_id == app_id
    ).first()
    
    if existing_favorito:
        raise HTTPException(status_code=400, detail="La aplicación ya está en favoritos")
    
    # Crear favorito
    favorito = Favorito(
        usuario_id=current_user.id,
        aplicacion_id=app_id,
        fecha=datetime.utcnow()
    )
    db.add(favorito)
    db.commit()
    
    return {"message": "Aplicación agregada a favoritos", "favorito_id": favorito.id}

@router.delete("/favoritos/{app_id}")
def remove_favorito(app_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Eliminar una aplicación de favoritos"""
    favorito = db.query(Favorito).filter(
        Favorito.usuario_id == current_user.id,
        Favorito.aplicacion_id == app_id
    ).first()
    
    if not favorito:
        raise HTTPException(status_code=404, detail="Favorito no encontrado")
    
    db.delete(favorito)
    db.commit()
    
    return {"message": "Aplicación eliminada de favoritos"}

@router.get("/favoritos", response_model=AppsListResponse)
def get_favoritos(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Listar aplicaciones favoritas del usuario"""
    favoritos = db.query(Favorito, App).join(App, Favorito.aplicacion_id == App.id).filter(
        Favorito.usuario_id == current_user.id
    ).all()
    
    apps = []
    for favorito, app in favoritos:
        # Contar reviews
        num_reviews = db.query(Review).filter(Review.aplicacion_id == app.id).count()
        reviews_sum = db.query(Review).filter(Review.aplicacion_id == app.id).all()
        avg_rating = sum(r.calificacion for r in reviews_sum) / len(reviews_sum) if reviews_sum else 0
        
        apps.append(
            AppResponse(
                id=app.id,
                nombre=app.nombre,
                descripcion=app.descripcion,
                categoria=app.categoria_obj.nombre if app.categoria_obj else "",
                url_aplicacion=app.url_aplicacion,
                propietario_id=app.propietario_id,
                propietario_nombre=app.propietario.nombre if app.propietario else "",
                imagen_portada=app.imagen_portada,
                precio=app.precio,
                url_video=app.url_video,
                plantilla_credenciales=app.plantilla_credenciales,
                num_resenas=num_reviews,
                calificacion_promedio=round(avg_rating, 2)
            )
        )
    
    return AppsListResponse(aplicaciones=apps)

@router.get("/favoritos/check/{app_id}")
def check_favorito(app_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Verificar si una aplicación está en favoritos"""
    favorito = db.query(Favorito).filter(
        Favorito.usuario_id == current_user.id,
        Favorito.aplicacion_id == app_id
    ).first()
    
    return {"is_favorito": favorito is not None}

# ==========================================
# ENDPOINTS DE NOTIFICACIONES
# ==========================================

@router.get("/notificaciones")
def get_notificaciones(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Obtener notificaciones del usuario"""
    notificaciones = db.query(Notificacion).filter(
        Notificacion.usuario_id == current_user.id
    ).order_by(Notificacion.fecha.desc()).all()
    
    return {
        "notificaciones": [
            {
                "id": notif.id,
                "titulo": notif.titulo,
                "mensaje": notif.mensaje,
                "tipo": notif.tipo,
                "leido": bool(notif.leido),
                "fecha": notif.fecha.strftime("%Y-%m-%d %H:%M:%S") if notif.fecha else ""
            }
            for notif in notificaciones
        ]
    }

@router.put("/notificaciones/{notif_id}/leer")
def marcar_notificacion_leida(notif_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Marcar una notificación como leída"""
    notificacion = db.query(Notificacion).filter(
        Notificacion.id == notif_id,
        Notificacion.usuario_id == current_user.id
    ).first()
    
    if not notificacion:
        raise HTTPException(status_code=404, detail="Notificación no encontrada")
    
    notificacion.leido = 1
    db.commit()
    
    return {"message": "Notificación marcada como leída"}

@router.put("/notificaciones/leer-todas")
def marcar_todas_leidas(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Marcar todas las notificaciones como leídas"""
    db.query(Notificacion).filter(
        Notificacion.usuario_id == current_user.id,
        Notificacion.leido == 0
    ).update({"leido": 1})
    
    db.commit()
    
    return {"message": "Todas las notificaciones marcadas como leídas"}

@router.get("/notificaciones/no-leidas/count")
def count_notificaciones_no_leidas(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Contar notificaciones no leídas"""
    count = db.query(Notificacion).filter(
        Notificacion.usuario_id == current_user.id,
        Notificacion.leido == 0
    ).count()
    
    return {"count": count}
