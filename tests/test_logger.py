"""Tests for core logger."""

import pytest
from pylogstream import Logger, StreamConfig


def test_logger_creates_record():
    logger = Logger(service="test-service")
    record = logger._make_record("INFO", "hello world", user_id="123")
    assert record["service"] == "test-service"
    assert record["message"] == "hello world"
    assert record["user_id"] == "123"
    assert record["level"] == "INFO"


def test_log_level_filtering():
    config = StreamConfig(level="WARNING")
    assert config.should_log("WARNING") is True
    assert config.should_log("ERROR") is True
    assert config.should_log("INFO") is False
    assert config.should_log("DEBUG") is False


@pytest.mark.asyncio
async def test_context_manager():
    logger = Logger(service="test")
    async with logger.context(correlation_id="abc-123", request_id="req-1"):
        record = logger._make_record("INFO", "inside context")
        assert record["correlation_id"] == "abc-123"


def test_default_config():
    config = StreamConfig()
    assert config.level == "INFO"
    assert config.backends == ["stdout"]
    assert config.format == "json"
