from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from ..database import get_db

from ..models import users
from ..schemas.esquemas import PARAMETROS_ID
from ..core import security


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model = list[users.UserPublic])
def database_user_completa(db: Session = Depends(get_db)):
    return db.exec(select(users.User)).all()


@router.get("/{id}", response_model = users.UserPublic)
def user_database(id: PARAMETROS_ID, db: Session = Depends(get_db)):

    user_buscado = db.exec(select(users.User).where(users.User.id == id)).first()

    if user_buscado is None:
        raise HTTPException(status_code = 404, detail = "el id no coincide con el de ningun usuario")

    return user_buscado


@router.post("/", response_model = users.UserPublic)
def crear_user(nuevo_user: users.UserCreate, db: Session = Depends(get_db)):

    if db.exec(select(users.User).where(users.User.nombre == nuevo_user.nombre)).first():
        raise HTTPException(status_code = 400, detail = "el nombre de usuaio ya esta en uso")
    if db.exec(select(users.User).where(users.User.email == nuevo_user.email)).first():
        raise HTTPException(status_code = 400, detail = "el email ya esta en uso")

    user_hash = security.get_hashed_password(nuevo_user.password)

    db_user = users.User(
        nombre = nuevo_user.nombre,
        email = nuevo_user.email,
        hashed_password = user_hash
    ) # normalmente usaria model_validate() para el @post, pero si hago eso no puedo integrar el user_hash a db_user
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


@router.put("/{id}", response_model = users.UserPublic)
def actualizar_user(id: PARAMETROS_ID, user_actualizado: users.UserCreate, db: Session = Depends(get_db)):

    db_user = db.exec(select(users.User).where(users.User.id == id)).first()

    if not db_user:
        raise HTTPException(status_code = 404, detail = "el id no coincide con el de ningun usuario")

    if db.exec(select(users.User).where(db_user.nombre == user_actualizado.nombre)).first():
        raise HTTPException(status_code = 400, detail = "el nombre de usuario ya esta en uso")
    if db.exec(select(users.User).where(db_user.email == user_actualizado.email)).first():
            raise HTTPException(status_code = 400, detail = "el email ya esta en uso")

    user_hash = security.get_hashed_password(db_user.password)

    db_user.nombre = user_actualizado.nombre
    db_user.email = user_actualizado.email
    db_user.contrasenia = user_hash

    db.commit()
    db.refresh(db_user)

    return db_user
# obviamente esto no tiene el mas minimo sentido, no deberias poder cambiarle la contrasenia al usuario que quieras
# asi nomas, normalmente esto tiene muchas mas capas de seguridad, pero de momento es para entender el concepto


@router.delete("/{id}", response_model = users.User)
def borrar_user(id: PARAMETROS_ID, db: Session = Depends(get_db)):

    user = db.exec(select(users.User).where(users.User.id == id)).first()

    if user is None:
        raise HTTPException(status_code = 404, detail = "el id no coincide con el de ningun usuario")

    db.delete(user)
    db.commit()

    return user
