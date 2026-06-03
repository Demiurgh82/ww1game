from Domain.Interfaces.IUnitService import IUnitService


class UnitService(IUnitService):
    def __init__(self, repository):
        self.repository = repository
    def place_unit(self,session_id:int, player_id, r:int, q:int, unit_type:int):
        pass
    def move_unit(self, unit_id:int, r:int, q:int):
        pass
    def attack_unit(self, unit_id:int, target_id:int):
        pass
    def get_all_units(self, session_id:int):
        pass