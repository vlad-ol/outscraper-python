from dataclasses import dataclass
from typing import List, Optional, Any


@dataclass
class SearchResultPage:
    items: List[Any]
    cursor: Optional[str]
    total_estimated: Optional[int]

    @property
    def has_more(self) -> bool:
        return self.cursor is not None
