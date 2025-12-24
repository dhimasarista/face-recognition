from fastapi import FastAPI, Request
from src.core.config import settings
from src.routes.api_v1 import api_router
from src.routes.web import web_router
from src.database.session import create_db_and_tables
from src.core.template import get_templates
from fastapi.templating import Jinja2Templates

# Create DB and tables
# In a real production app, you would use Alembic migrations
create_db_and_tables()


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

app.dependency_overrides[Jinja2Templates] = get_templates

# Include API router
app.include_router(api_router, prefix=settings.API_V1_STR)
app.include_router(web_router, prefix=settings.WEB_STR)