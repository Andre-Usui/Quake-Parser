from fastapi import FastAPI

from app.routers import getPreview

app = FastAPI()

app = FastAPI(title="Quake Parser API", version="1.0.0")
app.include_router(getPreview.router)


