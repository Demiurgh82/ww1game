import psycopg2
from Repositories.PlayerRepository import PlayerRepository
from Repositories.GameSessionRepository import GameSessionRepository
from Repositories.UnitRepository import UnitRepository
from Repositories.CapturePointRepository import CapturePointRepository
from Repositories.MapRepository import MapRepository
from BusinessLogic.PlayerService import PlayerService
from BusinessLogic.GameSessionService import GameSessionService
from BusinessLogic.UnitService import UnitService
from BusinessLogic.CapturePointService import CapturePointService
from BusinessLogic.MapService import MapService
from Controllers.PlayerController import PlayerController
from Controllers.GameSessionController import GameSessionController
from Controllers.UnitController import UnitController
from Controllers.CapturePointController import CapturePointController
from Controllers.MapController import MapController

class Container:
    def __init__(self):
        self.connection = psycopg2.connect(
            host="localhost",
            database="ww1game",
            user="gameuser",
            password="gamepass"
        )
        
        # Repositories
        self.player_repository = PlayerRepository(self.connection)
        self.session_repository = GameSessionRepository(self.connection)
        self.unit_repository = UnitRepository(self.connection)
        self.capture_point_repository = CapturePointRepository(self.connection)
        self.map_repository = MapRepository(self.connection)
        
        # Services
        self.player_service = PlayerService(self.player_repository)
        self.session_service = GameSessionService(self.session_repository)
        self.unit_service = UnitService(self.unit_repository)
        self.capture_point_service = CapturePointService(self.capture_point_repository)
        self.map_service = MapService(self.map_repository)
        
        # Controllers
        self.player_controller = PlayerController(self.player_service)
        self.session_controller = GameSessionController(self.session_service)
        self.unit_controller = UnitController(self.unit_service)
        self.capture_point_controller = CapturePointController(self.capture_point_service)
        self.map_controller = MapController(self.map_service)