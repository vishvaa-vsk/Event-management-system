from fastapi import FastAPI
from app.middleware.cors_middleware import add_cors
from app.controllers import event_controller, participant_controller

app = FastAPI()

add_cors(app)

app.include_router(event_controller.router)
app.include_router(participant_controller.router)
