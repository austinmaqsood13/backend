from app.database import Base, engine
from app.models import user  # import your models to register them

Base.metadata.create_all(bind=engine)

print("✅ Tables created successfully.")
