from abc import ABC, abstractmethod

class IPlayerController(ABC):
    @abstractmethod
    def register(self,login:str,password:str):
        pass
    @abstractmethod
    def login(self,login:str,password:str):
        pass
    @abstractmethod
    def get_player(self,player_id:int):
        pass
    @abstractmethod
    def delete_player(self,player_id:int):
        pass