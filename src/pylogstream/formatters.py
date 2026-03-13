"""Log formatters."""

import json
import time
from typing import Any, Dict


class Formatter:
    def format(self, record):
        raise NotImplementedError


class JSONFormatter(Formatter):
    def format(self, record):
        return json.dumps(record, default=str)


class CompactFormatter(Formatter):
    def format(self, record):
        ts = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(record.get("timestamp", 0)))
        level = record.get("level", "INFO")
        service = record.get("service", "unknown")
        message = record.get("message", "")
        return f"{ts} [{level}] {service}: {message}"
