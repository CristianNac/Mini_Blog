import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./blog.db")

engine_kwargs = {}

if DATABASE_URL.startswith('sqlite'):
    engine_kwargs["connect_args"] = {"check_same_thread":False}

engine = create_engine(DATABASE_URL, echo=False, future = True, **engine_kwargs)                #Echo muestra algo en la terminal y future es la sintaxis moderna

Session_Local = sessionmaker(bind=engine,autoflush=False, autocommit = False, class_=Session)                  #Autoflush no envia cambios hasta hacer el commit 


class Base(DeclarativeBase):
    pass

def get_db():
    db = Session_Local()
    try:
        yield db
    finally:
        db.close()