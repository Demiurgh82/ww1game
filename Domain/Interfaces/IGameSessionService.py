from abc import ABC, abstractmethod

class IGameSessionService(ABC):

    @abstractmethod
    def create_session(self, player1_id:int, map_id:int, scenario_type:str):
        pass
    @abstractmethod
    def join_session(self, session_id:int, player2_id:int):
        pass
    @abstractmethod
    def get_session(self, session_id:int):
        pass
    @abstractmethod
    def get_active_sessions(self):
        pass
    @abstractmethod
    def end_session(self, session_id:int):
        pass