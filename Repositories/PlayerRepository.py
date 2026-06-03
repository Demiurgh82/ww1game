import psycopg2
from Domain.Interfaces.IPlayerRepository import IPlayerRepository

class PlayerRepository(IPlayerRepository):
    def __init__(self, connection):
        self.connection = connection
    
    def create(self, username: str, password_hash: str):
        cursor = self.connection.cursor()
        cursor.execute("""
            insert into players (username, password_hash)
            values (%s, %s) returning id
        """, (username, password_hash))
        self.connection.commit()
        return cursor.fetchone()[0]
    
    def get_by_id(self, player_id: int):
        cursor = self.connection.cursor()
        cursor.execute("select * from players where id = %s", (player_id,))
        return cursor.fetchone()
    
    def get_by_username(self, username: str):
        cursor = self.connection.cursor()
        cursor.execute("select * from players where username = %s", (username,))
        return cursor.fetchone()

    
    def update(self, player_id: int, username: str):
        cursor = self.connection.cursor()
        cursor.execute("""
            update players set username = %s where id = %s
        """, (username, player_id))
        self.connection.commit()
    
    def delete(self, player_id: int):
        cursor = self.connection.cursor()
        cursor.execute("delete from players where id = %s", (player_id,))
        self.connection.commit() 