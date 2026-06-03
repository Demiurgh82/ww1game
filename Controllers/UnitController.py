from Domain.Interfaces.IUnitController import IUnitController
from Domain.Interfaces.IUnitService import IUnitService

class UnitController(IUnitController):
    def __init__(self, service: IUnitService):
        self.service = service
    def place_unit(self,session_id:int, player_id, r:int, q:int, unit_type:int):
        pass
    def move_unit(self, unit_id:int, r:int, q:int):
        pass
    def attack_unit(self, unit_id:int, target_id:int):
        pass
    def get_all_units(self, session_id:int):
        pass
    