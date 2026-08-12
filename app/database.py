from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Thay đổi thông tin kết nối MySQL theo môi trường thực tế (user:password@host:port/dbname)
MYSQL_URL = "mysql+pymysql://root:password@localhost:3306/healthcare_db"

engine = create_engine(MYSQL_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()