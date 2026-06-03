from Domain.Interfaces.IMapService import IMapService


class MapService(IMapService):

    def __init__(self,repository):
        self.repository = repository
    def get_all_maps(self):
        pass
    def get_map(self,map_id:int):
        pass
    def get_map_hexes(self,map_id:int):
        pass