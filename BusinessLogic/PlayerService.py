from Domain.Interfaces.IPlayerService import IPlayerService
import bcrypt

class PlayerService(IPlayerService):

    def __init__(self, repository):
        self.repository = repository
    def register(self, username:str, password:str):
        password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        return self.repository.create(username, password_hash)
    def login(self, username:str, password:str):
        player = self.repository.get_by_username(username)
        if player is None:
            return {"error": "Player not found"}
        if bcrypt.checkpw(password.encode(), player[2].encode()):
            return {"success": True, "player_id": player[0]}
        return {"error": "Invalid password"}
    def get_player(self, player_id:int):
        player = self.repository.get_by_id(player_id)
        if player is None:
            return {"error": "Player not found"}
        return {"id": player[0], "username": player[1], "created_at": str(player[3])}
    def delete_player(self, player_id:int):
        pass