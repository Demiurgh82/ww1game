from abc import ABC, abstractmethod

class IPlayerRepository(ABC):
    @abstractmethod
    def create(self, username: str, password_hash: str):
        pass
    @abstractmethod
    def get_by_id(self, player_id: int):
        pass
    @abstractmethod
    def update(self, player_id: int, username: str):
        pass
    @abstractmethod
    def delete(self, player_id: int):
        pass