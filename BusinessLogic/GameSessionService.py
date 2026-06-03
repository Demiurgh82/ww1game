from Domain.Interfaces.IGameSessionService import IGameSessionService


class GameSessionService(IGameSessionService):
    def __init__(self, repository):
        self.repository = repository
    
    def create_session(self, player1_id: int, map_id: int, scenario_type: str):
        pass
    
    def join_session(self, session_id: int, player2_id: int):
        pass
    
    def get_session(self, session_id: int):
        pass
    
    def get_active_sessions(self):
        pass
    
    def end_session(self, session_id: int):
        pass