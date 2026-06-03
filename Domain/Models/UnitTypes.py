from dataclasses import dataclass

@dataclass
class UnitType:
    id:int
    name:str
    max_hp:int
    cost:int
    max_range:int
    melee:int
    is_immune_to_ranged:bool
    specialist_type:str = None
    description:str = None
