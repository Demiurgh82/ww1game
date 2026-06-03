from dataclasses import dataclass

@dataclass
class MapHex:
    id:int
    map_id:int
    r:int
    q:int
    terrain_type:str
    is_capture_point:bool
    point_value:int
