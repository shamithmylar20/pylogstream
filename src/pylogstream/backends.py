"""Log output backends."""

import sys
import asyncio
from pathlib import Path
from typing import Optional


class StdoutBackend:
    def write(self, data):
        sys.stdout.write(data + "\n")
        sys.stdout.flush()


class FileBackend:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def write(self, data):
        with open(self.path, "a") as f:
            f.write(data + "\n")


class HTTPBackend:
    def __init__(self, url, batch_size=100, flush_interval=5.0, headers=None):
        self.url = url
        self.batch_size = batch_size
        self.flush_interval = flush_interval
        self.headers = headers or {}
        self._buffer = []

    def write(self, data):
        self._buffer.append(data)
        if len(self._buffer) >= self.batch_size:
            asyncio.create_task(self._flush())

    async def _flush(self):
        if not self._buffer:
            return
        batch = self._buffer[:self.batch_size]
        self._buffer = self._buffer[self.batch_size:]
        try:
            import aiohttp
            async with aiohttp.ClientSession() as session:
                await session.post(self.url, json=batch, headers=self.headers)
        except Exception:
            pass
