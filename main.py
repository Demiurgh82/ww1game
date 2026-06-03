from fastapi import FastAPI
from pydantic import BaseModel
from Container import Container
import bcrypt

app = FastAPI()
container = Container()

class PlayerRegisterRequest(BaseModel):
    username: str
    password: str

class PlayerLoginRequest(BaseModel):
    username: str
    password: str

@app.post("/player/login")
def login(request: PlayerLoginRequest):
    return container.player_controller.login(request.username, request.password)

@app.post("/player/register")
def register(request: PlayerRegisterRequest):
    return container.player_controller.register(request.username, request.password)

@app.get("/player/{player_id}")
def get_player(player_id: int):
    return container.player_controller.get_player(player_id)

@app.get("/")
def root():
    return {"message": "WW1 Game Server is running"}

