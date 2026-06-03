from dataclasses import dataclass
from datetime import datetime

@dataclass
class GameSession:
    id:int
    player1_id:int
    player2_id:int
    map_id:int
    scenario:str
    status:str
    winner_id:int=None
    current_turn:int
    created_at:datetime