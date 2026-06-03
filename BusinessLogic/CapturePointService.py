from Domain.Interfaces.ICapturePointService import ICapturePointService


class CapturePointService(ICapturePointService):
    def __init__(self,repository):
        self.repository = repository
    def get_all_points(self, session_id:int):
        pass
    def capture_point(self, session_id:int, player_id:int, r:int, q:int):
        pass
    def get_score(self, session_id:int, player_id:int):
        pass