from Domain.Interfaces.IMapController import IMapController
from Domain.Interfaces.IMapService import IMapService

class MapController(IMapController):
    def __init__(self, service: IMapService):
        self.service = service
    def get_all_maps(self):
        pass
    def get_map(self,map_id:int):
        pass
    def get_map_hexes(self,map_id:int):
        pass