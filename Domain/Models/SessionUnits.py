from dataclasses import dataclass

@dataclass
class SessionUnit:
    id:int
    session_id:int
    unit_type_id:int
    player_id:int
    r:int
    q:int
    current_hp:int
    is_alive:bool