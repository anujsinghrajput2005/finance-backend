from app.db.session import engine, Base
from app.models import user, record

Base.metadata.create_all(bind=engine)
print("Tables created successfully")
