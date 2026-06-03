from abc import ABC, abstractmethod

class IUnitController(ABC):
    @abstractmethod
    def place_unit(self,session_id:int, player_id, r:int, q:int, unit_type:int):
        pass
    @abstractmethod
    def move_unit(self, unit_id:int, r:int, q:int):
        pass
    @abstractmethod
    def attack_unit(self, unit_id:int, target_id:int):
        pass
    @abstractmethod
    def get_all_units(self, session_id:int):
        pass
    