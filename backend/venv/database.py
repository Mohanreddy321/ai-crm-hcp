from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+pymysql://root:Mohan%402003@localhost:3306/ai_crm"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)