from fastapi import FastAPI
from model.students import Students
from database import Base, engine
from controller.student_controller import router

app = FastAPI(title="Student API")
Base.metadata.create_all(engine)
app.include_router(router)