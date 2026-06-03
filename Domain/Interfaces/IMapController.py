from abc import ABC, abstractmethod

class IMapController(ABC):
    @abstractmethod
    def get_all_maps(self):
        pass
    @abstractmethod
    def get_map(self,map_id:int):
        pass
    @abstractmethod
    def get_map_hexes(self,map_id:int):
        pass