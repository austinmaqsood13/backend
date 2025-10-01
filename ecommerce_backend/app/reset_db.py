# reset_db.py
from app.database import Base, engine
from app.models import user, product, cart  # Import all models to register them

print("Dropping all tables...")
Base.metadata.drop_all(bind=engine)

print("Creating all tables...")
Base.metadata.create_all(bind=engine)

print("Done.")
