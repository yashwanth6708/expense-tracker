import pytest
from app.models import Category
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from fastapi.testclient import TestClient

from app.main import app
from app.database import Base
from app.auth import get_db as auth_get_db
from app.routers.auth import get_db as router_get_db
from app.routers.transaction import get_db as transaction_get_db

# Create a separate SQLite test database
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Override database dependency
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)

    db = TestingSessionLocal()
    db.add(Category(category_id=1, category_name="Food"))
    db.commit()
    db.close()

    app.dependency_overrides[auth_get_db] = override_get_db
    app.dependency_overrides[router_get_db] = override_get_db
    app.dependency_overrides[transaction_get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)
