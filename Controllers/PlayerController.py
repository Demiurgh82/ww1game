from Domain.Interfaces.IPlayerController import IPlayerController
from Domain.Interfaces.IPlayerService import IPlayerService

class PlayerController(IPlayerController):
    def __init__(self, service: IPlayerService):
        self.service = service

    def register(self,username:str,password:str):
        return self.service.register(username, password)

    def login(self, username: str, password: str):
        return self.service.login(username, password)

    def get_player(self, player_id: int):
        return self.service.get_player(player_id)

    def delete_player(self,player_id:int):
        pass