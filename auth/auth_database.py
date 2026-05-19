from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os

MYSQL_USER = os.getenv("MYSQL_USER", "root") 
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD","root")
MYSQL_HOST = os.getenv("MYSQL_HOST","localhost")
MYSQL_PORT = os.getenv("MYSQL_PORT","3306")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "fastapi_db") 

DATABASE_URL = F"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}"

#Connection 
engine = create_engine(DATABASE_URL,
                        echo= True,
                        pool_pre_ping= True)

## create session
SessionLocal = sessionmaker(autoflush=False, autocommit = False, bind = engine)

## stop session 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close   

# create Base 
Base = declarative_base()        