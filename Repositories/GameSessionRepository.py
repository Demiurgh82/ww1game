import psycopg2
from Domain.Interfaces.IGameSessionRepository import IGameSessionRepository

class GameSessionRepository(IGameSessionRepository):
    def __init__(self, connection):
        self.connection = connection
    
    def create(self, player1_id: int, map_id: int, scenario_type: str):
        cursor = self.connection.cursor()
        cursor.execute("""
            insert into game_sessions (player1_id, map_id, scenario_type)
            values (%s, %s, %s) returning id
        """, (player1_id, map_id, scenario_type))
        self.connection.commit()
        return cursor.fetchone()[0]
    
    def get_by_id(self, session_id: int):
        cursor = self.connection.cursor()
        cursor.execute("select * from game_sessions where id = %s", (session_id,))
        return cursor.fetchone()
    
    def get_active(self):
        cursor = self.connection.cursor()
        cursor.execute("select * from game_sessions where status = 'waiting'")
        return cursor.fetchall()
    
    def update_player2(self, session_id: int, player2_id: int):
        cursor = self.connection.cursor()
        cursor.execute("""
            update game_sessions set player2_id = %s where id = %s
        """, (player2_id, session_id))
        self.connection.commit()
    
    def update_status(self, session_id: int, status: str):
        cursor = self.connection.cursor()
        cursor.execute("""
            update game_sessions set status = %s where id = %s
        """, (status, session_id))
        self.connection.commit()
    
    def update_winner(self, session_id: int, winner_id: int):
        cursor = self.connection.cursor()
        cursor.execute("""
            update game_sessions set winner_id = %s where id = %s
        """, (winner_id, session_id))
        self.connection.commit()
    
    def update_current_turn(self, session_id: int, player_id: int):
        cursor = self.connection.cursor()
        cursor.execute("""
            update game_sessions set current_turn = %s where id = %s
        """, (player_id, session_id))
        self.connection.commit()