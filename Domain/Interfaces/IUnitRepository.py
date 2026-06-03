from abc import ABC, abstractmethod

class IUnitRepository(ABC):
    
    @abstractmethod
    def create(self, session_id: int, unit_type_id: int, player_id: int, q: int, r: int, current_hp: int):
        pass
    
    @abstractmethod
    def get_by_id(self, unit_id: int):
        pass
    
    @abstractmethod
    def get_by_session(self, session_id: int):
        pass
    
    @abstractmethod
    def update_position(self, unit_id: int, q: int, r: int):
        pass
    
    @abstractmethod
    def update_hp(self, unit_id: int, current_hp: int):
        pass
    
    @abstractmethod
    def kill(self, unit_id: int):
        pass