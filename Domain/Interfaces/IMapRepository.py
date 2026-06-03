from abc import ABC, abstractmethod

class IMapRepository(ABC):
    
    @abstractmethod
    def get_all(self):
        pass
    
    @abstractmethod
    def get_by_id(self, map_id: int):
        pass
    
    @abstractmethod
    def get_hexes(self, map_id: int):
        pass