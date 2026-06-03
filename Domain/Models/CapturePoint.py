from dataclasses import dataclass
from datetime import datetime

@dataclass
class CapturePoint:
    id:int
    session_id:int
    hex_id:int
    owned_by:int
    captured_at:datetime = None