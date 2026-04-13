from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql+psycopg2://youruser:123456@localhost:5432/travel_rec_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)