import psycopg2
from Domain.Interfaces.IMapRepository import IMapRepository

class MapRepository(IMapRepository):
    def __init__(self, connection):
        self.connection = connection
    
    def get_all(self):
        cursor = self.connection.cursor()
        cursor.execute("select * from maps")
        return cursor.fetchall()
    
    def get_by_id(self, map_id: int):
        cursor = self.connection.cursor()
        cursor.execute("select * from maps where id = %s", (map_id,))
        return cursor.fetchone()
    
    def get_hexes(self, map_id: int):
        cursor = self.connection.cursor()
        cursor.execute("select * from map_hexes where map_id = %s", (map_id,))
        return cursor.fetchall()