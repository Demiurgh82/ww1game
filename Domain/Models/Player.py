from dataclasses import dataclass
from datetime import datetime

@dataclass
class Player:
    id:int
    username:str
    password_hash:str
    created_at:datetime = None
