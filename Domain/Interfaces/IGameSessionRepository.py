from abc import ABC, abstractmethod

class IGameSessionRepository(ABC):
    
    @abstractmethod
    def create(self, player1_id: int, map_id: int, scenario_type: str):
        pass
    
    @abstractmethod
    def get_by_id(self, session_id: int):
        pass
    
    @abstractmethod
    def get_active(self):
        pass
    
    @abstractmethod
    def update_player2(self, session_id: int, player2_id: int):
        pass
    
    @abstractmethod
    def update_status(self, session_id: int, status: str):
        pass
    
    @abstractmethod
    def update_winner(self, session_id: int, winner_id: int):
        pass
    
    @abstractmethod
    def update_current_turn(self, session_id: int, player_id: int):
        pass