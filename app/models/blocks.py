from dataclasses import dataclass
from typing import List, Optional

@dataclass
class TextBlock:
    page: int
    text: str

@dataclass
class TableBlock:
    page: int
    rows: List[List[str]]

@dataclass
class ImageBlock:
    page: int
    image_path: str
