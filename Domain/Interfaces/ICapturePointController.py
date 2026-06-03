from abc import ABC, abstractmethod

class ICapturePointController(ABC):
    @abstractmethod
    def get_all_points(self, session_id:int):
        pass
    @abstractmethod
    def capture_point(self, session_id:int, player_id:int, r:int, q:int):
        pass
    @abstractmethod
    def get_score(self, session_id:int, player_id:int):
        pass