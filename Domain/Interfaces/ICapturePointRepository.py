from abc import ABC, abstractmethod

class ICapturePointRepository(ABC):
    
    @abstractmethod
    def create(self, session_id: int, hex_id: int):
        pass
    
    @abstractmethod
    def get_by_session(self, session_id: int):
        pass
    
    @abstractmethod
    def update_owner(self, capture_point_id: int, player_id: int):
        pass
    
    @abstractmethod
    def get_score(self, session_id: int, player_id: int):
        pass