from abc import ABC, abstractmethod

class IPlayerService(ABC):
    @abstractmethod
    def register(self, username:str, password:str):
        pass
    @abstractmethod
    def login(self, username:str, password:str):
        pass
    @abstractmethod
    def get_player(self, player_id:int):
        pass
    @abstractmethod
    def delete_player(self, player_id:int):
        pass