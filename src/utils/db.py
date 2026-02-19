from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from src.utils.settings import settings

# Base class for all ORM models. All database models will inherit from this class
# to automatically gain access to the SQLAlchemy ORM functionality
class Base(DeclarativeBase):
    pass

# Create a database engine that manages connections to the database
# The connection string is loaded from settings configuration
engine = create_engine(url=settings.DB_CONNECTION)

# Create a session factory that produces new database sessions
# Each session manages a connection to the database and tracks object changes
SessionLocal = sessionmaker(bind=engine)

def get_db():
    """
    Dependency injection function for FastAPI routes to get a database session.
    
    This is a generator function that yields a database session and ensures
    proper cleanup (closing the session) after use, even if an error occurs.
    
    Usage in FastAPI routes:
        @app.get("/items")
        def get_items(db: Session = Depends(get_db)):
            return db.query(Item).all()
    
    Yields:
        Session: A SQLAlchemy database session object for querying the database
    """
    session = SessionLocal()
    try:
        yield session
    finally:
        # Ensure the session is always closed to return the connection to the pool
        session.close()