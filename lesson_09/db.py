from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = (
    "postgresql+psycopg2://postgres:Muslima2026!@localhost:5432/postgres"
)

engine = create_engine(DATABASE_URL)

Session = sessionmaker(bind=engine)


def get_session():
    return Session()
