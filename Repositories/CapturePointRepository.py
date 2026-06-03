import psycopg2
from Domain.Interfaces.ICapturePointRepository import ICapturePointRepository

class CapturePointRepository(ICapturePointRepository):
    def __init__(self, connection):
        self.connection = connection
    
    def create(self, session_id: int, hex_id: int):
        cursor = self.connection.cursor()
        cursor.execute("""
            insert into capture_points (session_id, hex_id)
            values (%s, %s) returning id
        """, (session_id, hex_id))
        self.connection.commit()
        return cursor.fetchone()[0]
    
    def get_by_session(self, session_id: int):
        cursor = self.connection.cursor()
        cursor.execute("select * from capture_points where session_id = %s", (session_id,))
        return cursor.fetchall()
    
    def update_owner(self, capture_point_id: int, player_id: int):
        cursor = self.connection.cursor()
        cursor.execute("""
            update capture_points set owned_by = %s, captured_at = current_timestamp where id = %s
        """, (player_id, capture_point_id))
        self.connection.commit()
    
    def get_score(self, session_id: int, player_id: int):
        cursor = self.connection.cursor()
        cursor.execute("""
            select coalesce(sum(mh.point_value), 0)
            from capture_points cp
            join map_hexes mh on cp.hex_id = mh.id
            where cp.session_id = %s and cp.owned_by = %s
        """, (session_id, player_id))
        return cursor.fetchone()[0]