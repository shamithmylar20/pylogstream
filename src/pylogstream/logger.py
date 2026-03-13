"""Core logger implementation."""

import asyncio
import time
import uuid
from contextvars import ContextVar
from typing import Any, Optional

from .config import StreamConfig
from .formatters import JSONFormatter

_correlation_id: ContextVar[Optional[str]] = ContextVar("correlation_id", default=None)
_log_context: ContextVar[dict] = ContextVar("log_context", default={})


class LogContext:
    def __init__(self, logger, **kwargs):
        self._logger = logger
        self._kwargs = kwargs
        self._token = None

    async def __aenter__(self):
        ctx = _log_context.get().copy()
        ctx.update(self._kwargs)
        self._token = _log_context.set(ctx)
        if "correlation_id" in self._kwargs:
            _correlation_id.set(self._kwargs["correlation_id"])
        return self

    async def __aexit__(self, *args):
        if self._token:
            _log_context.reset(self._token)


class Logger:
    def __init__(self, service, config=None, formatter=None):
        self.service = service
        self.config = config or StreamConfig()
        self.formatter = formatter or JSONFormatter()
        self._backends = []

    def context(self, **kwargs):
        return LogContext(self, **kwargs)

    def _make_record(self, level, message, **kwargs):
        record = {
            "timestamp": time.time(),
            "level": level,
            "service": self.service,
            "message": message,
            "correlation_id": _correlation_id.get(),
            **_log_context.get(),
            **kwargs,
        }
        return record

    def debug(self, message, **kwargs):
        self._emit("DEBUG", message, **kwargs)

    def info(self, message, **kwargs):
        self._emit("INFO", message, **kwargs)

    def warning(self, message, **kwargs):
        self._emit("WARNING", message, **kwargs)

    def error(self, message, **kwargs):
        self._emit("ERROR", message, **kwargs)

    def _emit(self, level, message, **kwargs):
        if not self.config.should_log(level):
            return
        record = self._make_record(level, message, **kwargs)
        formatted = self.formatter.format(record)
        for backend in self._backends:
            backend.write(formatted)
