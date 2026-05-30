from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

url = "sqlite:///./todos.db"

engine = create_engine(url)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)