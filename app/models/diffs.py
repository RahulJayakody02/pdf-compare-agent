from dataclasses import dataclass
from typing import List

@dataclass
class TextDiff:
    page: int
    changes: List[str]

@dataclass
class TableDiff:
    page: int
    row_diffs: List[str]

@dataclass
class ImageDiff:
    page: int
    note: str

@dataclass
class FullReport:
    text_diffs: List[TextDiff]
    table_diffs: List[TableDiff]
    image_diffs: List[ImageDiff]
