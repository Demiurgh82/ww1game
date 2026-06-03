from Domain.Interfaces.IGameSessionController import IGameSessionController
from Domain.Interfaces.IGameSessionService import IGameSessionService

class GameSessionController(IGameSessionController):
    def __init__(self, service: IGameSessionService):
        self.service = service
    def create_session(self, player1_id:int, map_id:int, scenario_type:str):
        pass
    def join_session(self, session_id:int, player2_id:int):
        pass
    def get_session(self, session_id:int):
        pass
    def get_active_sessions():
        pass
    def end_session(self, session_id:int):
        pass