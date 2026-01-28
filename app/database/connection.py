from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

DATBASE_URL = "mssql+pyodbc://SLC-BNDLELA/SelfService_Kiosk?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes"

engine = create_engine(
    DATBASE_URL,
    echo=True,
    execution_options={"synchronize_session": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_DatabaseConnectionSession():
    dbSession = SessionLocal()
    try:
        yield dbSession
    finally:
        dbSession.close()