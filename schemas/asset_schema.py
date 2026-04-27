from dataclasses import dataclass
from typing import Optional

@dataclass
class Asset:
    asset_id: str
    asset_type: str # audio, image, video, avatar
    source_provider: str
    file_path: str
    is_cached: bool = False
