"""Tests for log formatters."""

import json
from pylogstream.formatters import JSONFormatter, CompactFormatter


def test_json_formatter():
    fmt = JSONFormatter()
    record = {"level": "INFO", "message": "test", "service": "api"}
    output = fmt.format(record)
    parsed = json.loads(output)
    assert parsed["level"] == "INFO"
    assert parsed["message"] == "test"


def test_compact_formatter():
    fmt = CompactFormatter()
    record = {"timestamp": 1700000000, "level": "ERROR", "service": "api", "message": "fail"}
    output = fmt.format(record)
    assert "[ERROR]" in output
    assert "api" in output
    assert "fail" in output
