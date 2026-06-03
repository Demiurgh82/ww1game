import psycopg2
from Domain.Interfaces.IUnitRepository import IUnitRepository

class UnitRepository(IUnitRepository):
    def __init__(self, connection):
        self.connection = connection
    
    def create(self, session_id: int, unit_type_id: int, player_id: int, q: int, r: int, current_hp: int):
        cursor = self.connection.cursor()
        cursor.execute("""
            insert into session_units (session_id, unit_type_id, player_id, q, r, current_hp)
            values (%s, %s, %s, %s, %s, %s) returning id
        """, (session_id, unit_type_id, player_id, q, r, current_hp))
        self.connection.commit()
        return cursor.fetchone()[0]
    
    def get_by_id(self, unit_id: int):
        cursor = self.connection.cursor()
        cursor.execute("select * from session_units where id = %s", (unit_id,))
        return cursor.fetchone()
    
    def get_by_session(self, session_id: int):
        cursor = self.connection.cursor()
        cursor.execute("select * from session_units where session_id = %s", (session_id,))
        return cursor.fetchall()
    
    def update_position(self, unit_id: int, q: int, r: int):
        cursor = self.connection.cursor()
        cursor.execute("""
            update session_units set q = %s, r = %s where id = %s
        """, (q, r, unit_id))
        self.connection.commit()
    
    def update_hp(self, unit_id: int, current_hp: int):
        cursor = self.connection.cursor()
        cursor.execute("""
            update session_units set current_hp = %s where id = %s
        """, (current_hp, unit_id))
        self.connection.commit()
    
    def kill(self, unit_id: int):
        cursor = self.connection.cursor()
        cursor.execute("""
            update session_units set is_alive = false where id = %s
        """, (unit_id,))
        self.connection.commit()