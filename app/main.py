from app.routes.auth_routes import auth_router
from fastapi import FastAPI

from app.routes.user_routes import user_router
from app.routes.habit_routes import habit_router
from app.routes.seed_routes import seed_router
from app.routes.stats_routes import stats_router

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include the user router without a prefix as required by the project guidelines.
app.include_router(user_router)
app.include_router(auth_router)
app.include_router(habit_router)
app.include_router(seed_router)
app.include_router(stats_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
