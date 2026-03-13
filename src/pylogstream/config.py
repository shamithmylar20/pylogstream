"""Configuration for pylogstream."""

from dataclasses import dataclass, field
from typing import List, Optional, Union

LEVEL_ORDER = {"DEBUG": 0, "INFO": 1, "WARNING": 2, "ERROR": 3, "CRITICAL": 4}


@dataclass
class StreamConfig:
    backends: List[Union[str, object]] = field(default_factory=lambda: ["stdout"])
    level: str = "INFO"
    format: str = "json"
    log_file: Optional[str] = None
    include_timestamp: bool = True
    include_hostname: bool = False
    batch_size: int = 100
    flush_interval: float = 5.0

    def should_log(self, level):
        return LEVEL_ORDER.get(level, 0) >= LEVEL_ORDER.get(self.level, 0)
