"""Tests for stream configuration."""

from pylogstream.config import StreamConfig, LEVEL_ORDER


def test_level_order():
    assert LEVEL_ORDER["DEBUG"] < LEVEL_ORDER["INFO"]
    assert LEVEL_ORDER["INFO"] < LEVEL_ORDER["WARNING"]
    assert LEVEL_ORDER["WARNING"] < LEVEL_ORDER["ERROR"]


def test_config_defaults():
    config = StreamConfig()
    assert config.level == "INFO"
    assert config.format == "json"
    assert config.batch_size == 100
    assert config.flush_interval == 5.0


def test_should_log():
    config = StreamConfig(level="ERROR")
    assert config.should_log("ERROR") is True
    assert config.should_log("CRITICAL") is True
    assert config.should_log("WARNING") is False
