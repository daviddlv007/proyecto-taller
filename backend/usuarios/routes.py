"""
DOMINIO: USUARIOS - Rutas
Endpoints para registro, login y gestión de usuarios
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import get_db, User, Rol
from schemas import UserRegisterDTO, UserLoginDTO, UserResponse
from usuarios.auth import get_password_hash, verify_password, create_access_token

router = APIRouter()

# ==========================================
# REGISTRO Y LOGIN DE USUARIOS
# ==========================================

@router.post("/usuario/auth/register", response_model=UserResponse, tags=["usuario"])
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

@router.post("/usuario/auth/login", response_model=UserResponse, tags=["usuario"])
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

@router.post("/desarrollador/auth/register", response_model=UserResponse, tags=["desarrollador"])
def register_desarrollador(user_data: UserRegisterDTO, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.correo == user_data.correo).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Correo ya registrado")
    
    rol_desarrollador = db.query(Rol).filter(Rol.nombre == "desarrollador").first()
    if not rol_desarrollador:
        rol_desarrollador = Rol(nombre="desarrollador")
        db.add(rol_desarrollador)
        db.flush()
    
    hashed_password = get_password_hash(user_data.contrasena)
    new_user = User(
        correo=user_data.correo,
        nombre=user_data.nombre,
        contrasena=hashed_password,
        rol_id=rol_desarrollador.id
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

@router.post("/desarrollador/auth/login", response_model=UserResponse, tags=["desarrollador"])
def login_desarrollador(login_data: UserLoginDTO, db: Session = Depends(get_db)):
    rol_desarrollador = db.query(Rol).filter(Rol.nombre == "desarrollador").first()
    if not rol_desarrollador:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Correo o contrasena incorrectos")
    
    user = db.query(User).filter(
        User.correo == login_data.correo,
        User.rol_id == rol_desarrollador.id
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
